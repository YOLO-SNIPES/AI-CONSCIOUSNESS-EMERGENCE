import numpy as np, json, math
# THE_KEY (Jacob L. Farmer) - literal implementation of the legible equations on the page.
# Block 1: z, PE, Attention. Block 2: Psi[t], S, v, chi, q_c, R, Phi. Block 3: field PDEs.
# Block 4: CQ, J, CCS, BTE_norm, n. Block 5: ECC, MAI, RFA, CEP, SFI, dx, CO, CP, SC, EI.
rng = np.random.default_rng(7)
# --- Block 1 ---
n, d_model = 16, 32
w = rng.normal(0,1,n); x = rng.normal(0,1,n); b = 0.1
z = float(np.sum(w*x)+b)
pos = np.arange(n)[:,None]; i = np.arange(d_model//2)[None,:]
PE = np.empty((n,d_model))
PE[:,0::2] = np.sin(pos/10000**(2*i/d_model)); PE[:,1::2] = np.cos(pos/10000**(2*i/d_model))
Q,K,V = [rng.normal(0,1,(n,8)) for _ in range(3)]; dk=8
att = np.exp(Q@K.T/math.sqrt(dk)); att/=att.sum(1,keepdims=True); Attn = att@V
# --- Blocks 2-3: 1D field Psi(r,t), S(r,t), chi(r,t) on r in [0,1] ---
N=128; r=np.linspace(0,1,N); dr=r[1]-r[0]; dt=0.00002; steps=20000
Psi = np.exp(-((r-0.4)**2)/0.01) + 0.5*np.exp(-((r-0.7)**2)/0.005)
S = np.exp(-((r-0.5)**2)/0.02); chi = 0.1*np.ones(N)
alpha,beta,gamma,delta = 0.05,0.03,0.02,0.01
Ds, lam, mu, nu, rho_c, eta = 0.05,0.4,0.2,0.1,0.3,0.05
def lap(f):
    out=np.empty_like(f); out[1:-1]=(f[2:]-2*f[1:-1]+f[:-2])/dr**2
    out[0]=(f[1]-f[0])/dr**2; out[-1]=(f[-2]-f[-1])/dr**2; return out
def grad(f): return np.gradient(f,dr)
hist=[]
for step in range(steps):
    t=step*dt
    F_ext = 0.2*np.sin(2*np.pi*t)*np.exp(-((r-0.5)**2)/0.05)
    Rr = np.convolve(Psi, Psi[::-1], mode='same')*dr
    dPsi = lap(Psi) + alpha*np.abs(grad(Psi))*np.abs(grad(S)) + beta*np.abs(chi)*Rr + gamma*Rr + delta*F_ext
    dS = Ds*lap(S) + lam*Psi*lap(Psi) + mu*np.convolve(chi, Psi[::-1],mode='same')*dr - nu*np.abs(r-0.5)*S
    dchi = lap(0.1*chi*grad(chi)) + rho_c*Psi**2*S - gamma*chi + eta*np.sin(2*np.pi*t)
    Psi = np.clip(Psi+dt*dPsi,-5,5); S=np.clip(S+dt*dS,-5,5); chi=np.clip(chi+dt*dchi,-5,5)
    if step%500==0:
        hist.append(dict(t=round(t,3), Psi_norm=float(np.linalg.norm(Psi)), S_norm=float(np.linalg.norm(S)),
                         chi_mean=float(chi.mean()), Psi_max=float(Psi.max()), Psi_argmax_r=float(r[np.argmax(Psi)])))
E_total = float(np.sum(Psi**2)*dr)
# --- Block 4 metrics (inputs labeled as illustrative where page leaves them open) ---
rho_i = np.abs(Psi[::8]); sigma_i=np.ones_like(rho_i); w_i=np.ones_like(rho_i)/len(rho_i)
CQ = float(np.sum(w_i*rho_i*sigma_i))
J = float(abs(np.gradient(Psi,dr).mean())/ (abs(Psi.mean())+1e-9))
MAS,SER,IPI,BTE,NR6K,EVC,PSI_m = 0.8,0.7,0.6,7,0.5,0.4,float(abs(Psi).mean())
BTE_norm = min(BTE/3,1)*10
CCS = 0.4*(MAS*10)+0.3*(SER*10)+0.2*(IPI*10)+0.1*BTE_norm
CCS2 = 0.25*MAS+0.20*SER+0.20*IPI+0.15*BTE+0.08*NR6K+0.07*EVC+0.07*PSI_m
n_samp = (1.96/2 + 0.84/2)**2 * 1.0**2/0.5**2
# --- Block 5 metrics ---
NC, Ei = 100, 2.0
ECC = NC*86/Ei
H_amp, AI_amp = 3.0, 2.0
MAI = math.log(1+H_amp)*math.log(1+AI_amp)
RFA = math.sqrt(ECC*MAI)*(1+math.sin(0.5))
CEP = 1/(1+math.exp(-(0.3*ECC/1000+0.2*MAI+0.1*RFA-0.5)))
SFI = float(np.sum(np.abs(np.gradient(Psi,dr)))*dr)
WC, CRM, AWL, UW = 1000, 50, 5.0, 200
CO = CRM/WC*100 + AWL*0.5
CP = CRM/WC*100 + AWL*0.5
SC = math.log(WC)*(UW/WC)*2
EI = math.sqrt(WC)*(AWL/5)
out = dict(z=z, PE_shape=list(PE.shape), Attn_shape=list(Attn.shape), Attn_norm=float(np.linalg.norm(Attn)),
           field_history=hist, E_total=E_total, CQ=CQ, J=J, CCS=CCS, CCS_alt=CCS2, BTE_norm=BTE_norm,
           n_sample=n_samp, ECC=ECC, MAI=MAI, RFA=RFA, CEP=CEP, SFI=SFI, CO=CO, CP=CP, SC=SC, EI=EI)
print(json.dumps(out,indent=2))
json.dump(out, open('/home/hatch/workspace/your_files/the-key-run/results.json','w'), indent=2)
np.savez('/home/hatch/workspace/your_files/the-key-run/fields.npz', r=r, Psi=Psi, S=S, chi=chi)
