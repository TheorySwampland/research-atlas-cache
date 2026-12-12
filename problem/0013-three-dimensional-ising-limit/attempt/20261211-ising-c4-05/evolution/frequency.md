# 无穷远端通量的频率约束

**条件推导。** 承[无穷远磁点 (1)–(2)](infinity.md)。取 $\widehat f(k)=\int e^{-ik\cdot y} f(y)\,dy$。则
$$
    Q_X(f,f)=\int_{\mathbb R^2}|\widehat f(k)|^2\psi_X(|k|)
                           \frac{d^2 k}{(2\pi)^2},\qquad
    \psi_X(\lambda)=\int_{\mathbb R^2}
                      (1-\cos(\lambda y_1))J_X(|y|)\,dy.
$$
存在固定 $1<A<\infty$、$c,C>0$，对每个 $\lambda>0$，
$$
 \boxed{\quad
     0\le\psi_X(\lambda)\le C\lambda,\qquad
       \int_{\lambda/A}^{A\lambda}\psi_X(t)\,dt\ge c\lambda^2 .
 \quad}                                                            \tag{1}
$$
此外 $\psi_X$ 在正半轴连续可微，且
$$
       |\psi_X'(\lambda)|\le C,\qquad
       |\psi_X'(\lambda')-\psi_X'(\lambda)|
                \le C |(\lambda'-\lambda)/\lambda|^{1/2},
                 \quad \lambda/2\le\lambda'\le2\lambda.             \tag{2}
$$
因而每个倍率环中都有一段相对宽度统一为正的区间，$\psi_X(t)\ge c't$。若 $\psi_X(\lambda)=0$，在其附近 $\psi_X(t)\le C\lambda^{-1/2}|t-\lambda|^{3/2}$。

## 证明

型的 Fourier 表达由差分平方先作 Plancherel 得出，绝对积分用 $|J_X(r)|\lesssim r^{-3}$。符号连续、上盖 $C\lambda$，非负性由型的正性取放大的调制紧支窗。固定光滑紧支 $f$，支撑在单位盘内且积分非零。对 $f(\lambda\,\cdot)$ 用[下盖 (2)](infinity.md)并换频率得
$$
        \int |\widehat f(k)|^2\psi_X(\lambda|k|)\,d^2 k
                                              \ge c_f\lambda .
$$
上盖与 Schwartz 尾使 $|k|\notin[1/A,A]$ 的部分至多右侧一半，$A$ 充分大固定。对其余部分用 $\|\widehat f\|_\infty$ 上盖，再用极坐标即得 (1)。

令 $j_0(u)=(2\pi)^{-1}\int_0^{2\pi}\cos(u\cos\theta)\,d\theta$。$u\ge1$ 时 $|j_0^{(m)}(u)|\lesssim u^{-1/2}$ 对 $m=0,1,2$ 成立。只须移去距 $0,\pi,2\pi$ 不超过 $u^{-1/2}$ 的小弧，其余在相位上分部积分一次，端项及 $1/\sin\theta$ 的总变差费用都至多 $C u^{-1/2}$。$u\le1$ 时 $|j_0'(u)|\le C u$、$|j_0''(u)|\le C$。所以
$$
        \psi_X'(\lambda)
          =-2\pi\int_0^\infty j_0'(\lambda r)J_X(r)r^2\,dr
$$
绝对收敛且上盖一致。取 $\epsilon=|\lambda'-\lambda|/\lambda$，$\lambda r\le1$ 用差 $C\epsilon\lambda r$，$1\le\lambda r\le1/\epsilon$ 用 $C\epsilon(\lambda r)^{1/2}$，更远用 $C(\lambda r)^{-1/2}$。以 $dr/r$ 取积分，得 (2)。

## 缩放

令 $X_s=X(s\,\cdot)/g_X(s)$，$f_s(y)=f(y/s)$。按[面位移 (3)](../energy/normal.md)或应力的长度换元，
$$
    Q_{X_s}(f,g)=s^{-1}Q_X(f_s,g_s),\qquad
    J_{X_s}(r)=s^3 J_X(sr),\qquad
    \psi_{X_s}(\lambda)=s\,\psi_X(\lambda/s).
$$
确实分子中每个法向通量多一个 $s$，分母中面密度多 $s^3$，磁窗在归一化后恰为 $A_{sN}$。若单条切线有尺度律，则 $\psi_X(\lambda)=c_X\lambda$，且 $c_X>0$，$J_X(r)$ 也是正的常数倍 $r^{-3}$。本页 (1) 只有频带平均下盖。[外底面测试](lower.md)另给逐频率正下盖。物理空间核的符号及由频率识别整条磁场律仍待证。
