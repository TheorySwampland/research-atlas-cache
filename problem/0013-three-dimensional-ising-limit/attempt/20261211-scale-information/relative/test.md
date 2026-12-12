# 一枚固定磁窗与一列应力向量

ising-04，Lacia。采用[单侧自旋 (1)–(6)](chiral.md)、[应力投影 (1)–(5)](channels.md)、02 [逐切线高自旋 (1)–(5)](../../20261211-ising-c4-02-entropy/tail.md)、t16w [单切线线段 (1)](../../20261211-conformal-locality/light/single.md)、[一阶调和矩选择 (2)](../../20261211-conformal-locality/escape/length/average.md)及各自候选输入。固定原题三维零场最近邻临界 Ising 的任意实际切线 $X$，不作轨道平均。以下证明一个判据及其与整份磁波的区别，**尚未证明判据的上盖**。

## 固定选择

令 $l_j=2^{-j}/8,\ \lambda_j=7+2(j-1)$，$j=1,2,\dots$。取独立变量 $U_j$，在 $[0,l_j]$ 上分别有密度
$$
            \frac{\lambda_j e^{\lambda_j u}}{e^{\lambda_j l_j}-1}.
$$
令 $w$ 为 $\sum_j U_j$ 的密度。它非负，积分一，支在 $[0,1/8]$，且在全轴光滑。确实特征函数对任意整数 $m$ 都可只在前 $m$ 项取高频逆幂上盖，其余上盖一，故任意次幂加权后仍可积。固定一枚非负、积分一、光滑紧支于 $(0,1/20)$ 的 $\zeta$，设
$$
                 \eta(y,z)=\zeta(y)(z-y)^{-2} w(\log(z-y))
                              \quad (z>y) .
$$
其它地方补零。这一枚测试落在两个固定的紧分离横窗内，令 $L=\sup_{\operatorname{supp}\eta}(z-y)$。所有 $X$ 使用同一枚 $\eta$。

取 $K>L$，设 $Q=\mathbf1_{\{S>2,\ 2S/M<K\}}$，只在正质量上读。定义普通向量
$$
       x_k= Q\, B_{R_k} U^t_{R_k},\qquad R_k=2^k,\qquad
          V_n=\frac1{\sqrt n}\mathbf1_{M\le 4^n}\sum_{k=1}^n x_k .
$$
记号 $U_R^t=R^2\kappa(Z_R+Z_{-R})/4$，$B_R=2MS/(R^2+M^2)$。在 $Q$ 上 $0\le B_R<K$，无需对 $U_R^t$ 假定自旋算子域。令
$$
       C_X=-\int\eta(y,z)\,r\int_0^1 P_X(r,u)\,du\,dy\,dz,\qquad r=z-y .
$$
下述常数中的 $\theta=2\beta-1<1/2$，$0<\alpha<1$ 将取为 $\alpha>1/2$。有
$$
  \boxed{\qquad
      \|V_n\|\le C,\qquad
         n^{-1/2}\langle b^\sharp_\eta,V_n\rangle\longrightarrow C_X.
     \qquad}                                                       \tag{1}
$$
$\|V_n\|$ 的上盖可取与 $X$ 无关。$b_\eta^\sharp=b(-i M)$ 可用[欧氏值 (3)](rest.md)逐行读取。令 $P_n$ 表到 $\mathbb C V_n$ 的正交投影，$V_n=0$ 时取零投影。相应地，在上游成立时有
$$
 \boxed{\quad
    \text{完整 Comparator C}\quad\Longleftrightarrow\quad
             \forall X\quad \liminf_{n\to\infty}
                    \frac{\|P_n\mathbf1_{M\le 4^n} b_\eta^\sharp\|^2}{n}=0 .
       \quad}                                                       \tag{2}
$$
$P_n$ 仅依赖实际 $X$ 的应力与共同谱数据，秩至多一，与 $\eta$ 的形状无关。只用了常数 $K$ 大于长端这一项。并不要求 $\mathbf1_{M\le 4^n} b^\sharp_\eta$ 自己有这样的上盖，后者实际失败，见末节。

## 角窗在原点的一阶零点

先取一份光滑紧窗 $f$ 支于 $\tfrac12<|x|<4$。02 高自旋稿的逐切线结论及真实剪切修正给
$$
               \|D_p f(B_p) U_p^t\|\le C_f \qquad(p\ge1),
                  \qquad D_p^2=1+M^2/p^2 .
$$
在大端使用该稿 (1)，因 $\mathscr R$ 只将 $B$ 变号。$d\zeta_X$ 在固定离零环一致有限，由正长度尾和二阶矩。其余紧段直接用 $O(\sqrt p)$ 的图上盖。横反射给另一半波。现在以 $a>0$ 为角窗长度单位，按 $\sigma_{\log a}X$ 搬回，$p=aR$，质量乘 $a$，角乘子变为 $B_R/a$，$U_p^t$ 搬回是 $\sqrt a\,U_R^t$。因此
$$
      \|D_R f(B_R/a)U_R^t\|^2
          \le C_f\min(R,1/a) \qquad (R\ge 2).
$$
$Ra<1$ 取原有图上盖。令 $f$ 在 $1\le |x|\le2$ 上为一，按 $a\le K$ 的二幂环求和，得
$$
 \boxed{\qquad
       \|D_R Q B_R^\alpha U_R^t\|\le C_{\alpha,K},
                      \qquad 1/2<\alpha<1 .
       \qquad}                                                     \tag{3}
$$
这里 $Q B_R^\alpha$ 只在 $Q$ 上取正数幂，正交补延零。

记 $\widetilde V_n=n^{-1/2}\sum_{k=1}^n x_k$。按 (3)，对任意通常向量 $v$，
$$
   \sum_{k\ge1}|\langle v,x_k\rangle|^2
      \le C_{\alpha,K}^2
          \sum_{k\ge1}\|D_{R_k}^{-1}Q B_{R_k}^{1-\alpha}v\|^2
                          \le C'\|v\|^2 .                          \tag{4}
$$
逐谱点在 $R_k\le M$ 用 $D_{R_k}^{-1}\le R_k/M$，在 $R_k>M$ 用 $B_{R_k}\le K M^2/R_k^2$。两份二幂和一致有界。故 $\|\widetilde V_n\|$ 以及 $\|V_n\|$ 皆一致有界。

在单侧测试 (3) 的第一矩中，$2S/M\ge K$ 的 $b^\sharp_\eta$ 是普通向量，由应力投影稿 (3) 和小质量带上盖。该部分配对趋零。具体先将 $h(t)=t$ 如单侧稿 (4) 后换成固定紧支的光滑版本，仍在 $[-K,K]$ 取原值。按 (3) 同一证明有 $\|D_R h(B_R)U_R^t\|\le C_h$。在 $b^\sharp_\eta$ 的普通向量部分先限 $M,|S|$ 于固定有界段，此处 $|h(B_R)|=O(R^{-2})$，用 $U_R^t$ 的原有 $O(\sqrt R)$ 界。再用上述一致界放开。$0\le S\le2$ 的贡献为 $O(R^{\theta-1/2})$，因 $|B_R|\le 2/R$ 且 $\|D_R^{-1}b^\sharp_\eta\|\le C R^\theta$。所以
$$
                       \langle b^\sharp_\eta,x_k\rangle\to C_X .
$$
按单侧稿 (1) 与 (3)，在 $x_k$ 配对中截去 $M>4^n$ 的误差至多 $C R_k(4^n)^{\theta-1}$，$k\le n$ 时一致趋零。取算术平均即得 (1)。

## 为什么只取一枚磁窗

有更强的单侧结论，
$$
     \boxed{\qquad
          \text{完整 C}\ \Longleftrightarrow\
                       \forall X\quad C_X\ge0 .
         \qquad}                                                    \tag{4a}
$$
为此将 t16w [一阶调和矩 (1)](../../20261211-conformal-locality/escape/length/average.md) 的 Gaussian 平均精确分为上述固定紧窗再作一次**正平均**。

具体令 $G$ 为率一、形状 $a=7/2$ 的 Gamma 变量。存在实变量 $V$，与 $U=\sum_j U_j$ 独立，使
$$
                         \tfrac12\log G\ \overset d=\ U+V .
                                                                    \tag{4b}
$$
证明取独立指数变量 $E_j$，率 $\lambda_j$。令 $n_j=\lfloor E_j/l_j\rfloor$，$U_j=l_j-(E_j-l_j n_j)$。由密度的指数形式，$U_j$ 有开头的密度并与 $n_j$ 独立。随机变量
$$
         Y_N=\tfrac12\log N-\sum_{j=1}^N E_j
$$
在二次空间收敛，因 $\sum_j\lambda_j^{-2}<\infty$ 且均值收敛。其特征函数为
$$
   N^{it/2}\prod_{j\le N}\frac{\lambda_j}{\lambda_j+it}
    = N^{it/2}\frac{\Gamma(a+it/2)\Gamma(a+N)}
                      {\Gamma(a)\Gamma(a+N+it/2)}
       \longrightarrow\frac{\Gamma(a+it/2)}{\Gamma(a)}.
$$
故极限具有 $\tfrac12\log G$ 的分布。$Y_N-\sum_{j\le N}U_j$ 仅依赖整数 $n_j$，其二次极限 $V$ 也如此，得 (4b)。

写 $f_X(s)=\int_0^1P_X(e^s,u)du$。按 t16w 线段稿及伸缩协变，
$$
      f_{\sigma_t X}(s)= f_X(s+t)/K_X(e^t),\qquad
           C_X=-\mathbb E f_X(U).
$$
第二式按 $r=e^s$ 换元，正好消去两份 $r$。$f_X$ 连续且绝对值至多 $C K_X(e^s)$，由 $f_Y(0)$ 对所有实际 $Y$ 的共同上盖。因此 $f_X(U+V)$ 绝对可积，因在 $s\to-\infty$ 只付 $e^{-2\beta s}$ 且 $\beta<3/4<a$。若 $C_X\ge0$ 对每枚实际切线成立，取其所有尺度换元即得 $\mathbb E f_X(t+U)\le0$ 对每个 $t$。由独立性和 (4b)，
$$
     2\int_0^\infty s^6 e^{-s^2}f_X(\log s)ds
         =\Gamma(7/2)\mathbb E f_X(U+V)\le0 .
$$
这就是 t16w 的 $\widetilde L_X(1)\le0$，给出完整 C。逆向若 C 成立，所有实际切线有尺度律，按应力投影稿 $x_k=0$，故 $C_X=0$。这证明 (4a)。

若 (2) 的右端成立，按 (1) 和 Cauchy，每枚实际切线均有 $C_X=0$，用 (4a) 即给正向所需的 C。反向仍由 $x_k=0$ 直接得到。特别 C 失败时必有一枚实际切线使同一固定测试的 (1) 极限**严格负**。上述选择也可把所有 $l_j$ 同乘任意固定正比例，横窗相应调整，只要保留两端正隙。

## 整份固定磁波不能这样截

实际上对每枚实际 $X$，即使它本身有尺度律，也有
$$
 \boxed{\qquad
       \liminf_{T\to\infty}
         \frac{\|\mathbf1_{\{M\le T\}}Q b^\sharp_\eta\|^2}{\log T}>0 .
       \qquad}                                                     \tag{5}
$$
以下也适用于任一非零非负实光滑分离 $\eta$，仍取 $K>\sup r$。只需为**给定** $\eta$ 找到 02 [远位置角剖面 (1)](../../20261211-ising-c4-02-entropy/front/flux.md)的某个 $h,g$ 给非零极限，$h$ 支在 $(0,r_-)$ 中，$r_-=\inf_{\operatorname{supp}\eta}r$，$g$ 紧支在任意指定的非空开段 $O\subset\mathbb R^\times$。其余按应力投影稿 (4)–(5) 对远位置波的论证即可，$2S/M\ge K$ 的尾由该稿 (3) 消失。

写 $\eta_0(r)=\int\eta(y,y+r)dy$。若这些极限全为零，则对每个 $0<\ell<r_-$ 和每个实 $q$ 均有
$$
          \int\eta_0(r)(r-\ell)
              \partial_\ell^2\!\left[e^{iq\ell}
                       \Pi_X(q;r,\ell/r)\right]dr=0 .              \tag{6}
$$
确实先对 $h$ 分部两次。此时远端的 $g(r)h(r)$ 项恒为零。对每个内点，所余 Fourier 核实轴上对 $q$ 指数衰减，因热积分中
$r^2l+w'(1-w')q^2/(4l)\ge r\sqrt{w'(1-w')}|q|$
在所读紧片有正的指数系数，这里 $w'=\ell/r$。在 $\ell$ 微分时导数由热波加固定阶质量幂及指数吸收。于是 $g$ 槽之核对位置实解析，先由 $O$ 上消失推至整轴，再作 Fourier 反演得 (6)。

设 $A(q,\ell)=\int\eta_0(r)(r-\ell)\Pi_X(q;r,\ell/r)dr$，$G(q,\ell)=\int\eta_0(r)\Pi_X(q;r,\ell/r)dr$。$\Pi_X$ 为实函数。$q\ne0$ 时 (6) 的虚部与实部分别给
$$
                    A'=-G,\qquad G'=q^2 A ,
$$
撇号为 $\ell$ 导数，第二式用到 $(A'+G)'=0$。故
$A(q,\ell)^2+q^{-2}G(q,\ell)^2$
在此开区间内与 $\ell$ 无关。取任何一个固定内点，因热积分的指数衰减，此常数于 $|q|\to\infty$ 趋零。

另一方面，对每个**固定** $q$，有 $\Pi_X(q;r,\ell/r)\to 2D(r)/r$ 于 $\ell\downarrow0$，$D(r)=-K_X'(r)/2>0$。核验这一步。按 02 远位置稿的热积分，令 $J$ 为磁嵌入，$j_t=J[e^{-tm^2}]$。其中 $\mu(e^{iqx})$ 换成恒等的部分由热参数相加直接取极限。其余一腿用
$$
      \|(1-\mu(e^{iqx}))j_t\|
                \le C_q\|\kappa j_t\|
                \le C'_q t(t^{-\delta_-/2}+t^{-\delta_+/2})
$$
和 $\|j_u\|\le C\sum_{\delta=\delta_\pm}u^{-\delta/2}$，取 $t=w'/(4l),\ u=(1-w')/(4l)$，见 02 [磁热波 (2) 前的证明](../../20261211-ising-c4-02-entropy/front/magnetic.md#零向二阶和迹)。$w'\le1/2$ 时乘 $l^{1/2}e^{-r^2l}$ 后在零端最多 $C_q l^{-1/2}$，大端仍有指数，故该差在各 $r$ 正紧段一致趋零。于是 $A(q,0)=2\int\eta_0(r)D(r)dr>0$ 与 $q$ 无关，和内点的常数趋零矛盾。这就证明 (5)。

**余项。** (2) 只要求应力二阶矩的一枚特定方向有次对数平方增长。(5) 说明它不可能单凭磁波的总负阶范数给出。两份实角窗的符号及单侧谱支撑尚未化为反向相关不等式。
