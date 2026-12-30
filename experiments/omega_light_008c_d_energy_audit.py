import csv, math
import numpy as np

def run_case(gamma=0.0, dx=1.0, dt=0.25, N=1400, T_end=3000.0,
             thickness=100.0, sigma_max=0.12, frequency=0.04,
             pulse_width=60.0, source_x=300.0, source_amplitude=0.02):
    x=np.arange(N)*dx
    eps=np.where(x < 600.0, 1.5, 2.0)
    de=np.where(x < 600.0, 2.5, 1.2)
    w0=2*np.pi*0.12
    E=np.zeros(N); P=np.zeros(N); Pm=np.zeros(N)
    Hm=np.zeros(N-1); Hp=np.zeros(N-1)
    se=np.zeros(N); sh=np.zeros(N-1)
    cells=thickness/dx
    for i in range(N):
        d=min(i,N-1-i)
        if d<cells: se[i]=sigma_max*((cells-d)/cells)**3
    for i in range(N-1):
        d=min(i+0.5,N-1-(i+0.5))
        if d<cells: sh[i]=sigma_max*((cells-d)/cells)**3
    damp_e=np.exp(-se*dt/2)
    damp_h=np.exp(-sh*dt/2)
    src=round(source_x/dx)
    den=1+gamma*dt/2
    aa=(1-gamma*dt/2)/den
    bb=de*w0*w0*dt*dt/den
    cc=(2-w0*w0*dt*dt)/den
    def energy(E,Hm,Hp,P,Pm):
        Uf=0.5*dx*(np.sum(eps*E*E)+np.sum(Hp*Hm))
        Up=0.5*dx*np.sum((P-Pm)**2/(dt*dt*de*w0*w0)+P*Pm/de)
        return float(Uf+Up),float(Uf),float(Up)
    U0,_,_=energy(E,Hm,Hp,P,Pm)
    source_work=0.0; material_loss=0.0; sponge_loss=0.0; defect_sum=0.0
    max_step_identity=0.0
    steps=round(T_end/dt)
    for n in range(steps):
        D=eps*E+P
        Dnext=D.copy()
        Dnext[1:-1] += (dt/dx)*(Hp[:-1]-Hp[1:])
        t=n*dt
        J=source_amplitude*math.exp(-0.5*((t-100.0)/pulse_width)**2)*math.cos(2*math.pi*frequency*(t-100.0))
        q=dt*J
        Dnext[src]+=q
        Pnext=cc*P-aa*Pm+bb*E
        Enext=(Dnext-Pnext)/eps
        source_work_step=dx*q*0.5*(E[src]+Enext[src])
        source_work += source_work_step
        Enext[0]=0.0; Enext[-1]=0.0
        Hnext=Hp-(dt/dx)*(Enext[1:]-Enext[:-1])
        vmid=(Pnext-Pm)/(2*dt)
        step_loss=gamma*dt*dx*np.sum(vmid*vmid/(de*w0*w0))
        material_loss += float(step_loss)
        defect=dx*np.sum(-0.5*(Enext+E)*(Pnext-P)+0.5*E*(Pnext-Pm))
        defect_sum += float(defect)
        Upre,_,_=energy(Enext,Hp,Hnext,Pnext,P)
        Epost=Enext*damp_e
        Ppost=Pnext*damp_e
        Pmpost=P*damp_e
        Hnextpost=Hnext*damp_h
        Hppost=Hp*damp_h
        Upost,_,_=energy(Epost,Hppost,Hnextpost,Ppost,Pmpost)
        sponge_loss += Upre-Upost
        step_total=Upost-energy(E,Hm,Hp,P,Pm)[0]+step_loss+(Upre-Upost)-source_work_step
        max_step_identity=max(max_step_identity,abs(step_total-defect))
        E,Pm,P=Epost,Pmpost,Ppost
        Hm,Hp=Hppost,Hnextpost
    Uf,_,_=energy(E,Hm,Hp,P,Pm)
    residual=Uf+material_loss+sponge_loss-U0-source_work
    return dict(gamma=gamma,N=N,dx=dx,dt=dt,steps=steps,T_end=T_end,
      U_initial=U0,U_final=Uf,source_work=source_work,
      Lorentz_damping_loss=material_loss,sponge_loss=sponge_loss,
      global_balance_residual=residual,relative_global_balance_residual=residual/max(abs(source_work),abs(U0),1e-30),
      accumulated_coupling_defect=defect_sum,
      residual_minus_defect=residual-defect_sum,
      max_step_identity_minus_defect=max_step_identity,
      sponge_absorbed_fraction=sponge_loss/(source_work+U0) if source_work+U0 else 0)

def main():
    cases=[dict(gamma=0.0),dict(gamma=0.01),
           dict(gamma=0.0,dx=0.5,dt=0.125,N=2800,thickness=100.0),
           dict(gamma=0.01,dx=0.5,dt=0.125,N=2800,thickness=100.0)]
    rows=[run_case(**case) for case in cases]
    with open("omega_light_008c_d_energy_audit.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    for row in rows: print(row)

if __name__=="__main__": main()
