# 任一反例都须在正长度紧带上严格破坏四分之一 Hardy 界

## 结论

取 [02 原格回归 (1)、(7)][ret] 和[自旋尾 (1) 前][spin] 的反例测度 $m$，在非固定实际切线上伸缩不变，$\int b\,dm=1$。可有无限总质量。不限制平均双迹谱。全部输入保持原稿的候选前提。用 [03 余弦判据 (1)–(4)][neu] 的偶内部空间，$H=M^2$ 为质量平方，$r=\Lambda$ 为真长度，$\zeta_X$ 为全偶首项的局部代表。取固定应力方向
$$
            U=J_c1,\qquad J_c=J_t+J_\ell/2,\qquad
            C_1=(1+H)^{-1}U .
$$
**若 Comparator C 失败，存在两张固定实窗 $f,g\in C_c^\infty(0,\infty)$，使正 $m$ 测度的实际切线同时满足**
$$
 \boxed{\qquad
     w_X=f(r)\zeta_X+g(r)C_1,\qquad
            \|Mw_X\|^2<\tfrac14\|w_X/r\|^2 .
 \qquad}                                                         \tag{1}
$$
只取两枚径向方向，且支在同一个避开零和无穷的紧长度带。可把 $1/4$ 换成一个严格较小的正数，容许缩小正测度集合。故仅有边界延拓压低振子能量的运动被排除，只要在紧带内这两方向仍有 Hardy 界。该结论也排除了在径向表示中满足标量抗磁下界的回归，见第 4 节。

关键在于不预设 $\zeta$ 的长度密度。先对第一方向的 Hardy 型作一次半轴变分，得到有界单调量，原格的端点平衡将整张谱测度锁定。随后第二方向只用到与第一方向的交叉项，恢复应力余弦判据的取等。下面不使用联络型的自伴性，也不对无限测度积分常数。

## 1　把第一方向的能量写成标量型

下标 $X$ 能省则省。记 $\mu_X(dr)=d\|E_r\zeta_X\|^2$，$E_r$ 为长度谱投影族。由[余弦判据][neu]及其证明，
$$
 \begin{gathered}
 \mu_X([0,l])\lesssim l,\qquad H\zeta=0,\qquad
   \|M(f(r)\zeta)\|^2=\int |f'(r)|^2d\mu_X(r),\\
 a_c=\langle U,C_1\rangle\asymp1,\quad
 \psi=C_1/a_c,\quad (H+1)\psi=U/a_c,\quad rU=0,\\
 \|\mathbf1_{r\le l}(\psi-\zeta)\|\le C l^{1/2+\eta}
       \quad(0<l\le1),\qquad \langle\psi,\zeta\rangle=1/a_c .
                                                                    \tag{2}
 \end{gathered}
$$
$H\zeta=0$ 按有界长度的型测试读。说明最后全轴配对。$\psi$ 在 $r\ge R\ge1$ 上有指数范数尾，由 $J_c$ 的余弦支撑和质量累计上盖，将 $(1+M^2)^{-1}$ 的余弦时间核在远端分成单位宽光滑片，片上指数衰减，两次分部即可求和。用同稿 (3) 的 $z_b=C_b/a_c(b)$ 逼近 $\zeta$，$b\downarrow0$，有 $\|\mathbf1_{r\le l}z_b\|\lesssim\sqrt l$，故可换入全轴配对。而 $\langle\psi,z_b\rangle=1/a_c-\langle M\psi,Mz_b\rangle$，$\|Mz_b\|\lesssim\sqrt b$。

置 $x=\log r$，令 $\nu_X(dx)$ 为 $r^{-1}\mu_X(dr)$ 在此变量下的推前。单位长区间的质量一致有界。按[回归二分稿 (3) 后][alt]，$\sigma_t X$ 将长度除以 $e^t$，局部代表拉回的因子为 $e^{-t/2}$，故
$$
                \nu_{\sigma_tX}(B)=\nu_X(B+t).
$$
对实 $F\in C_c^\infty(\mathbb R)$，置 $f(r)=\sqrt r F(\log r)$。由 (2)，
$$
 \|M(f\zeta)\|^2-\tfrac14\|f\zeta/r\|^2
        = I_X(F),\qquad
 I_X(F)=\int (F'^2+FF')\,d\nu_X .                                  \tag{3}
$$
$FF'$ 项不能直接删去。

以下用到 $\int h\,d\nu_X$ 对固定的光滑紧窗 $h$ 为 Borel，且在固定集每点连续。这也是[回归二分稿 (3) 后][alt]对对偶波的论证，紧长度窗更直接。先按 (2) 所用的 $z_b$ 在同一有界长度段一致逼近 $\zeta$，固定 $b>0$ 时用该稿所引应力真空腿及有界连续长度函数的强收敛，$a_c(b)$ 亦由共同质量上盖先作两端截断。若 $X$ 是固定点，平移不变性使 $\nu_X=B_X dx$。

## 2　半轴变分消去整条尺度漂移

设不存在 (1) 的正测度违反。可先限到可数稠密窗族，再取共同满测集。确实各带上的乘子按 $C^1$ 范数连续作用于质量型域，由[内部型 (3)][mass]的平方乘子公式，对 $f$ 与 $(K^2-f^2)^{1/2}$ 相加即可。对 $\zeta$ 先加共同大平台。固定窗读数的可测性用可测谱截断后送极限。因此几乎每条切线上两方向张成的整个实试探空间满足 Hardy 非负性。特别 $I_X(F)\ge0$ 对所有实紧窗成立。

令 $K_0$ 为满足后一标量性质的集合。它是伸缩不变 Borel 集，含固定集。在 $K_0$ 上定义
$$
    L(X)=\inf_{F\in\mathcal L} I_X(F),\qquad
    R(X)=\inf_{G\in\mathcal R} I_X(G).
$$
$\mathcal L$ 取实光滑函数，充分靠左为零，在 $[0,\infty)$ 及其一邻域为一。$\mathcal R$ 取其左右反转。仅导数有支撑的段参与积分。各取一张固定过渡窗给出一致上盖。把左右过渡拼成紧窗，得 $L+R\ge0$，故二者也有一致下盖。二者皆可用可数稠密族取下确界。

在固定点 $Y$ 上，$\nu_Y=B_Ydx$，过渡可任意拉长，故
$$
             L(Y)=B_Y/2,\qquad R(Y)=-B_Y/2 .
$$
对 $K_0$ 中趋于 $Y$ 的序列，固定过渡的连续性给两个上半连续界，再以 $L+R\ge0$ 同时得到下半连续。故 $L$ 可延拓成全切线集上有界 Borel 函数，在每个固定点连续。具体在 $K_0$ 外取 $\tfrac12\int h\,d\nu_X$，其中 $h$ 为积分一的固定非负光滑紧窗。

时间向前移动时，左过渡有更大的可用范围。平移公式给
$$
                       L(\sigma_t X)\le L(X)
                         \qquad(X\in K_0,\ t\ge0).
$$
取任意正整数 $n$，$L-L\circ\sigma_n$ 的负部在 $m$ 下为零，按[端点平衡 (6)–(7)][ret]其积分为零。明确地，将该差沿 $[0,1]$ 积分即为 $J-J\circ\sigma_1$，其中 $J(X)=\int_0^n L(\sigma_tX)\,dt$ 在固定集连续。此处用到原格提供的平衡，单独的无限测度不变性不足。于是几乎处处所有整数时刻的 $L$ 都相等，负整数用不变性。

在任一这样的轨道上，取实紧窗 $\phi$，其支在 $(-n,n)$。先在 $-n$ 以前完成任意一次左过渡，再接 $1+\epsilon\phi$，得到 $n$ 以前完成的左过渡。对第一段取下确界，有
$$
 L(\sigma_n X)\le L(\sigma_{-n} X)
     +\epsilon\int\phi'\,d\nu_X
     +\epsilon^2 I_X(\phi).
$$
两端相同，$\epsilon$ 可正可负，故 $\int\phi'\,d\nu_X=0$。从而在共同满测集上
$$
                   \nu_X=B_X dx,\qquad \mu_X=B_X dr.               \tag{4}
$$
$B_X$ 可随轨道变动。证明没有将正测度回归误换成逐点周期。

## 3　临界交叉项与一维预解式

固定上述满测集内同时满足两方向非负性的 $X$。设
$$
        \mathcal Q(u,v)=\langle Mu,Mv\rangle
                          -\tfrac14\langle u/r,v/r\rangle .
$$
用共同实结构，所有径向窗取实数。取光滑实紧窗 $F$ 在零附近等于一，令 $u_n=\sqrt r\,F((\log r)/n)\zeta$。由 (3)–(4)，
$$
        \mathcal Q(u_n,u_n)=B_X n^{-1}\int |F'|^2\longrightarrow0 .
$$
与 $g(r)\psi$ 作型 Cauchy，得 $\mathcal Q(u_n,g\psi)\to0$。对每一固定正紧带，充分大 $n$ 后可在这一配对中把 $u_n$ 换成 $\sqrt r\,\zeta$。理由是质量型在正距长度带间局域，见[径向联络 (4) 后][conn]，对两枚截断之差即可使用。

写 $D=[H,r]$。同一内部型给 $[H,f(r)]=f'D-f''$ 于正紧带。可从 $[r,[H,r]]=2$ 对多项式归纳，再作带内光滑逼近，或者用联络稿 (4) 前的函数演算。由 $H\zeta=0$，
$$
      (H-\tfrac1{4r^2})(\sqrt r\,\zeta)
                        =\frac{1}{2\sqrt r}D\zeta .
$$
因此对所有实光滑正紧带窗 $h$，有
$$
                   \langle h(r)\psi,D\zeta\rangle=0 .              \tag{5}
$$
这是型配对。没有把 $\psi$ 以外的测试放入交叉槽，也没有要求 $D\zeta$ 是通常的 Hilbert 向量。

令 $\beta(dr)=\langle\psi,E(dr)\zeta\rangle$，$E$ 为长度谱测度。对任一 $\phi\in C_c^\infty(0,\infty)$，由 (2)、(5)，
$$
      -\int\phi\,d\beta=\langle H\psi,\phi\zeta\rangle
         =\langle\psi,H(\phi\zeta)\rangle=-\int\phi''\,d\beta .
$$
故 $\beta''=\beta$ 于正半轴。全变差在远端可积，排除 $e^r$。零点无质量，且短长度估计与 (4) 给
$$
      \beta([0,l])=B_Xl+O(l^{1+\eta}) .
$$
于是 $\beta(dr)=B_Xe^{-r}dr$。全轴积分与 (2) 比较，得到
$$
         1/a_c=B_X=2\|e^{-r}\zeta\|^2 .
$$
这是[余弦判据 (1)][neu] 在 $p=1$ 的精确取等。由同稿 (2)，$Z_X=0$ 于正长度。此结论对 $m$ 几乎所有切线成立，违反[自旋尾 (1) 前][spin]的严格正性
$\int\Re\langle Z_X,\nu_X^{\rm pos}(1)Z_X\rangle\,dm>0$。这里 $\nu_X^{\rm pos}$ 表示该稿的位置差算子，与 (3) 中的长度测度分开。矛盾证明 (1)。固定窗后按可数严格余量分层即可得统一余量。

## 4　排除的运动和未决处

例如在正长度直积分 $L^2(dr;\mathcal N)$ 中，若在上述两方向的紧带试探上有
$$
          \|Mw\|^2\ \ge\ \int_0^\infty
                        |\partial_r\|w(r)\|_{\mathcal N}|^2\,dr ,
$$
则一维 Hardy 界立即与 (1) 冲突。取无限测度时允许先用任意有限测度中心集截断这两方向，要求该界也适用于这些截断。在 (1) 的正测度集合内取有限正测度子集即可。尤其无需控制所有静止自旋的径向导数。

与[振子两槽][alt]不同，本结论适用于两种双迹分支，所需下界仅涉及正紧带内的两枚应力方向，系数 $1/4$ 由 $\sqrt r$ 的临界截断产生。质量型的二重交换子只确定二次导数的系数，允许联络项与角能量的抵消。单靠该式尚不能断言 Hardy 非负。真实问题被压到了两方向上有无这种抵消，特别是当第一方向的长度谱已经平坦时，仍须排除 (5) 所测的交叉项。本页没有证明 C。

[ret]: ../../20261211-ising-c4-02-entropy/balance/return.md
[spin]: ../../20261211-ising-c4-02-entropy/balance/spin.md
[neu]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[conn]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
[alt]: ../../20261211-ising-c4-02-entropy/beam/alternative.md
