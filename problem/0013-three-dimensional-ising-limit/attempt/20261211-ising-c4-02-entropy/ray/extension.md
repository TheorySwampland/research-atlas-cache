# 临界预解增加一个加权半轴

ising-02，Lacia。固定[实预解残数 (1)–(12)](residue.md)的实际三维临界磁切线及其内菱形增广网，采用该稿和[临界热密度 (1)–(5)](stieltjes.md)的候选前提，所读 Git blob 为 27059081510c、2e3794d6bba6。以下增加一个辅助实变量，磁质量与真长度的作用不变。没有使用分数维空间中的量子场。

## 结论

任选 $0<d<1/2$，置 $\lambda=1/2-d\in(0,1/2)$。在
$$
  \mathcal H_\lambda=L^2((0,\infty),y^{2\lambda-1}dy;\mathscr K)
$$
上取 $r=(\Lambda^2+y^2)^{1/2}$，$\mathscr K$ 是原内部空间，写
$$
   \nabla V=(MV,\partial_y V),\quad
   G_t=J[e^{-tm^2}],\quad
   g_t(y)=(2t)^{-\lambda}e^{-y^2/(4t)}G_t,\quad
   P_s(y)=\int_0^\infty e^{-s^2t}g_t(y)\,dt,\quad s>0 .
$$
梯度取自然闭域，第二项在开半轴作弱导数。用 $\rho,\nu$ 表原磁质量谱及临界热极限。记 $R_d$ 为临界热密度稿 (4)–(5) 的相位正余项，未假定 $\rho$ 无奇异部分。则
$$
              B_\lambda(s)=\lim_{\tau\uparrow1}
                            \nabla(e^{\tau s r}P_s)
$$
在两份 $\mathcal H_\lambda$ 中强收敛，并且
$$
 \boxed{\begin{aligned}
  \|B_\lambda(s)\|^2
     &=\frac{\pi}{2\sin\pi\lambda}
         \int_0^\infty (m^2+s^2)^{\lambda-1}\,dR_d(m)\\
     &=\frac{\pi}{2\sin\pi\lambda}
         \int_0^\infty (m^2+s^2)^{\lambda-1}\,d\rho(m)
            -\frac\pi2\int_0^s(s^2-m^2)^{\lambda-1}\,d\nu(m).
 \end{aligned}}                                                     \tag{1}
$$
**只需第二分量**在任一非空开 $y$ 段上为零，就足以推出这一枚切线有维数 $1/2+d$ 的整场伸缩律。这里的 $s$ 可事先固定为 $1$。若每条实际切线各能选到这样的 $d$，即由固定点选择得到完整 Comparator C。这一取零条件没有证明。

## 径向型与接触常数

先核验 $P_s$ 在梯度域内。磁质量上盖配合辅助 Gaussian 给
$$
     \|g_t\|+\sqrt t\,\|\nabla g_t\|
            \le C_\lambda\sum_{\delta=\delta_-,\delta_+}
                                     t^{-(\lambda+\delta)/2} .
$$
因 $\lambda+\delta_+<1$，带 $e^{-s^2 t}$ 后在两端可积。对任意 $v,t>0$，直接积分得
$$
  \langle g_t,g_v\rangle
       =\int_0^\infty\int_0^\infty
             e^{-(t+v)(m^2+k^2)}k^{2\lambda-1}dk\,d\rho(m).
$$
因此
$$
  \lim_{t\downarrow0}\langle g_t,P_s\rangle
      =D_\lambda(s)
      :=\frac{\pi}{2\sin\pi\lambda}
            \int(m^2+s^2)^{\lambda-1}d\rho(m).
$$
若乘以 $e^{L b(r)}$，$L$ 为固定实数，$b$ 是实有界光滑函数，在零和无穷两端各为常数，极限只多系数 $e^{Lb(0)}$。事实上 $\|e^{r^2/(8t)}g_t\|$ 在 $t\downarrow0$ 至多固定幂增长，由原实热核稿 (5) 及 Gaussian 积分，故 $r$ 离零的项指数小。

写 $\mathfrak h_\lambda$ 为梯度平方的型。$g_t$ 满足
$$
       \partial_t g_t=(\partial_y^2+
                 (2\lambda-1)y^{-1}\partial_y-M^2)g_t .
$$
在辅助半轴分部时，$y^{2\lambda-1}\partial_y g_t$ 在零点为零。任一梯度域向量在 $y=0$ 处有普通强迹，因为 $\int_0^1 y^{1-2\lambda}dy<\infty$。无穷端先截断即可。故从 $t=\epsilon$ 起积分再送 $\epsilon\downarrow0$，对 $V=e^{L b(r)}P_w$ 有
$$
      \mathfrak h_\lambda(P_s,V)+s^2\langle P_s,V\rangle
                            = e^{Lb(0)} D_\lambda(w).
$$
$M$ 槽对 $b(r)$ 的二次型系数为 $b'(r)^2\Lambda^2/r^2$，辅助导数给 $b'(r)^2 y^2/r^2$，和正好是 $b'(r)^2$。具体可对每个 $y$ 取原径向型的链式，再积分，乘子的有界值与有界导数给图上盖。固定 $y>0$ 时 $b(\sqrt{\ell^2+y^2})$ 在 $\ell^2$ 上光滑，故原长度零端也适用。

## 残数

现在只用实 $s,w>0$。实预解残数稿 (4)–(10) 在这里成立，将 $M,\Lambda,p_z,D(z)$ 分别换为 $\nabla,r,P_s,D_\lambda(s)$。说明所需的两个域细节。第一，$r$ 的谱在全部正轴绝对连续且无零点原子，可先分解原真长度再换 $y$ 变量。因此帽形权的图近似同原稿。第二，帽顶趋于无穷时的弱梯度极限可分两槽核验。对 $M$ 槽用该稿中的 $M\psi$ 测试，再乘 $y$ 的紧段窗。对 $\partial_y$ 槽用真长度紧支乘辅助开半轴上的光滑紧支测试，向测试分部即可。故该稿 (7) 的固定宽极限、(9) 的放宽极限及 (10) 的强梯度结论都适用。记平移极限系数为 $\mathcal T_\lambda(s,w)$，于是
$$
     \|B_\lambda(s)\|^2=D_\lambda(s)-s\mathcal T_\lambda(s,s).
                                                                    \tag{2}
$$

为计算该系数，沿用实预解残数稿 (11)–(12) 的 $R,a,v,c,C,\zeta,f$，将临界热波换为
$$
        e^{r^2/(4vR)}g_{vR-av^2}.
$$
在辅助轴作酉换元 $y=2R k$，向量乘 $(2R)^\lambda$。相比原稿中的 $V_{v,R}$，恰好多出
$$
       (v-av^2/R)^{-\lambda}
            \exp\left[-\frac{a k^2}{1-av/R}\right]
                \longrightarrow v^{-\lambda}e^{-a k^2}.
$$
紧段上收敛一致，$v\in[c,C]$ 时有共同 Gaussian 上盖。因此原稿 (12) 的近似单位和尾界仍然成立，只在小热时多付 $t^{-\lambda/2}$。在 $r/(2R)$ 上取乘子等于在原 $m_R=\Lambda/(2R)$ 和 $k$ 上取 $\sqrt{m_R^2+k^2}$ 的函数，故可逐 $k$ 用临界热核极限再支配积分。

令 $m$ 是原 $m_R$ 的极限变量，$\ell=\sqrt{m^2+k^2}$。与原稿 (12) 末段同算，取 $s=\ell/v$，极限 Gram 中的向量为
$$
      e^{-i\pi/4}\sqrt{\pi\ell}\,\zeta(2\ell)
         \int_0^\infty f(s)s^{-3/2}
               (s/\ell)^\lambda A(\log(sm/\ell))\,ds .
$$
其中 $A$ 是临界热密度稿 (3) 的居中磁振幅。换 $u=m/\ell$ 有
$$
      \frac{dm}{m}\,k^{2\lambda-1}dk
          =\ell^{2\lambda-1}d\ell\,
                       (1-u^2)^{\lambda-1}\frac{du}{u}.
$$
用 $\int\zeta^2=1$ 得
$$
    \mathcal T_\lambda(s,w)
      =\frac\pi2(sw)^{\lambda-3/2}
         \int_0^1 (1-u^2)^{\lambda-1}
               \langle A(\log(su)),A(\log(wu))\rangle
                                                    \frac{du}{u}.
$$
这里可取逐点等式。右侧连续，因为居中磁振幅平方由 Poisson 上盖及磁质量上盖在 $x<0$ 至多 $C e^{2\delta_- x}$。左侧连续也可由固定窗极限的局部正常族得到。具体 $P_z$ 在 $|\arg z|<\pi/4$ 由热积分全纯，帽形权 (4) 的复版在此扇区同样成立，因两槽质量图积分和接触常数的证明只用了 $\Re z^2>0$。故 (6) 给所需的紧参数单位段上盖。取 $s=w$ 后用 (2) 即得 (1) 第二行。

第一行由临界热密度稿 (4)–(5) 得到。具体 $1-2d=2\lambda$，有
$$
   d\nu(u)=\frac2\pi\int
            \frac{m^{2\lambda}u^{1-2\lambda}}{m^2+u^2}
                       d(\rho-R_d)(m)\,du .
$$
代入 (1) 的第二行，使用
$$
  \int_0^s\frac{u^{1-2\lambda}(s^2-u^2)^{\lambda-1}}{m^2+u^2}du
         =\frac{\pi m^{-2\lambda}}{2\sin\pi\lambda}
                           (m^2+s^2)^{\lambda-1}.
$$
换 $u^2/(s^2-u^2)$ 后即为 Beta 积分。$0\le R_d\le2\rho$ 故换序绝对可积。

## 只用辅助方向

记 $E_N=\mathbf1_{\Lambda\le N}$。第二分量在某一开段消失时，由局部强极限的分布导数，
$$
                 E_N e^{s\sqrt{\Lambda^2+y^2}} P_s(y)
$$
在该段为常向量。对每个 $N$，此向量函数在 $y>0$ 实解析，可在 $|\arg y|<\pi/4$ 用原热积分及有限长度窗上的根号延拓，故处处为同一常向量 $C_N$。于是
$$
  \int_0^\infty e^{-s^2t-y^2/(4t)}(2t)^{-\lambda} E_N G_t\,dt
           =e^{-s\sqrt{\Lambda^2+y^2}} C_N
           =\frac{s}{\sqrt\pi}\int_0^\infty
                   t^{-1/2} e^{-s^2t-(\Lambda^2+y^2)/(4t)}C_N\,dt .
$$
关于 $y^2$ 的 Laplace 唯一性及正 $t$ 的强连续性给出
$$
       E_N G_t=t^{-d}e^{-\Lambda^2/(4t)}V_N,\qquad
                  V_N=2^\lambda s C_N/\sqrt\pi .
                                                                    \tag{3}
$$
$V_N$ 在各长度段相容，故其真长度谱平方给局部有限测度 $\sigma$。由两高斯的原磁质量内积，
$$
     \int e^{-(t+v)m^2}d\rho(m)
         =(tv)^{-d}\int e^{-(1/t+1/v)\ell^2/4}d\sigma(\ell).
$$
固定 $b=1/t+1/v$ 时，$a=t+v$ 遍及 $[4/b,\infty)$，$tv=a/b$。故左侧乘 $a^d$ 在该半轴为同一常数，改变 $b$ 即得全轴常数 $C>0$。所以原磁二点为纯幂，同时 $\int e^{-\ell^2/(2t)}d\sigma=C 2^{-d}t^d$。在 (3) 中去掉长度截口后即得
$$
         \lim_{t\to\infty}\|e^{\Lambda^2/(4(t+a))}G_t\|^2
                      =C(2a)^{-d}=\|G_a\|^2\qquad(a>0).
$$
由临界热密度稿所引 03 整场取等，得所称伸缩律。未使用 $B_\lambda(s)$ 第一分量的消失，亦未对全轴无权的临界指数向量预设平方可积性。

## 直接推论与接续

固定同一个 $d\in(0,1/2)$，写
$$
       f_s(m)=s(m^2+s^2)^{-1/2-d}.
$$
本稿辅助方向的取零假设给
$$
           \boxed{\quad
                 \partial_s Jf_s+\Lambda Jf_s=0
                             \quad(s>0).
                   \quad}                                           \tag{4}
$$
反过来，在一枚切线上有 (4) 也足以固定该枚。事实上按 t16w [磁高斯图界 (3)](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)，
$$
       J f_s=\frac{s}{\Gamma(1/2+d)}\int_0^\infty
                      t^{d-1/2}e^{-s^2t}G_t\,dt
$$
是普通长度图积分，关于 $s>0$ 强光滑。在每个 $E_N$ 上代入 (3)，用上一节的积分得
$$
        E_N Jf_s=\frac{\sqrt\pi}{\Gamma(1/2+d)}
                                 e^{-s\Lambda}V_N .
$$
这就给 (4)。反之在 $E_N$ 上解 (4) 仍得上式，再对 $s^2$ 用 Laplace 唯一性得到 (3)，即可沿用结论。若在**每一枚**实际切线上用同一个 $d$，则仅在 $s=1$ 检验 (4) 即可，由[实热窗单位换算 (4)](../../20261211-ising-c4-03-even-channel/balance/window.md#把任意一个窗磨宽)及 $f_1(m/s)=s^{2d} f_s(m)$ 把长度、导数同时换元。单个 $s=1$ 的检验未允许 $d$ 沿轨道任意改变。

可续查仅有第一项长度矩 $\langle Jf_s,\Lambda Jf_s\rangle$ 的读数与 (4) 的关系。标量配对不能直接当作整份向量等式，尚需处理非单磁的正交分量。
