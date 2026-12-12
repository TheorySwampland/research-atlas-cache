# 四支合并后的反向支撑与逐质量临界值

Lacia，t16v。用[定宽 (1)–(4)](packet.md)、[平均空间 (1)–(3)](space.md)、[两岸 (1)–(6)](inner.md)、[共同型 (1)–(4)](pencil.md)的题定真实切线与候选输入，另用 t16y [反向零向增长 (1)](../../../20261211-scale-rigidity/sphere/indicator.md)和 t16x [全角图 (1)–(2)](../../../20261211-ising-kac-fold/mellin/whole.md)。保留 $G=\sqrt{E+M}$ 对应的两个符号。它们未必各自有定宽紧性。以下只要求它们对移动带的正交投影。

## 两组输入

在平均稿的全空间中投影至该稿四条件定义的闭空间，记投影 $\Pi$。在取可分版本前，先把下面两份收缩的像也列入生成族。定义
$$
 \mathcal J_{\pm}v=[e^{\pm itF}v],\qquad
 \mathcal G_{\pm}v=\Pi[e^{\pm itG}v],\qquad
 \mathcal K v=\mathcal J_+v+\mathcal J_-v+
                         \mathcal G_+v+\mathcal G_-v .
$$
投影后的四份像两两正交。各自按以下规则交织输出的 $S_u,C,(H_0,\mathbf H)$ 及其联合谱。令 $r=\pm F$ 或 $r=\pm G$ 为相应输入的有号频率，$\epsilon=1$ 或 $-1$ 表 $F$ 或 $G$，
$$
          e^{iur},\qquad \mathbf p/r,\qquad
            (r^2+\epsilon M,\mathbf p).
                                                                  \tag{1}
$$
在第二组上 $0<M<r^2/2$ 几乎处处。事实上投影 $\Pi$ 约化相关的酉群，此处只用平均稿的不变性。两组输入在投影前按 $S$、物理平移交织显然，缩放推进的交织用平均稿对 $F$ 的同一逐点差商，$M$ 不受实推进影响。四份像由 $\operatorname{sgn}(r)$ 和 $\operatorname{sgn}(H_0-r^2)$ 区别，因质量严格正。特别
$$
           2\|v\|^2\le\|\mathcal K v\|^2\le4\|v\|^2 .
$$
在[两岸 (1)](inner.md)的表示中写 $k_v(r)=(\mathcal K v)(r)$，则
$$
 \begin{gathered}
       U(r)^* k_v(r)=h_{v,v}(r),\\
       (2H_0(r)-C(r)^2-r^2) k_v(r)=0,\qquad
       (\mathbf H(r)-r C(r)) k_v(r)=0 .
                                                                  \tag{2}
 \end{gathered}
$$
$h_{v,v}$ 是两岸稿 (2) 取 $v_+=v_-=v$。末行按联合谱支撑，$C^2$ 为两份平方之和，若各项无界可同时先在联合紧谱截断。

## 反向支撑

令 $\mathscr B=\bigcup_b\mathbf1_{A\le b}\mathcal H$，其中 $A=2\sqrt P$。暂不假设 $v\in\mathscr B$，则对 $b>0$，
$$
          \boxed{\quad
          \|\mathbf1_{s>b}\widehat k_v(s)\|
                      \le 2\|\mathbf1_{A>b}v\| .
             \quad}                                                \tag{3}
$$
确实在 $A\le b$ 上，由定宽稿 (3) 得到每个 $t>0$ 时
$$
           \mathbf1_{R_t>b}
             \left(e^{itF}+e^{-itF}+e^{itG}+e^{-itG}\right)v=0.
$$
取任意支在 $(b,\infty)$ 的连续紧支窗。其逐项函数演算在 $\mathcal L$ 上与 $R$ 的函数演算相同，先在紧谱段用三角逼近，余项由谱紧。该算子及其伴随均保 $\mathcal L$，故可穿过 $\Pi$。极限 $R=-i\partial_r$，由此得到 (3) 的零右边情形。再切原波及用 $\|\mathcal K\|\le2$ 即可。这里没有分别去掉两个 $G$ 分量。

对每个 $0\ne v\in\mathscr B$ 有三个精确相同的谱上端，
$$
  \boxed{\quad
      \sup\operatorname{supp} E_A v
         =\sup\operatorname{supp}\widehat k_v
         =\sup\operatorname{supp}\widehat h_{v,v}.
       \quad}                                                      \tag{4}
$$
首个上端最大由 (3)。中间不小于最后一个，由 (2) 及 $U(\bar z)^*$ 在下半面有界全纯，故保持 Fourier 上谱，也可将上端平移至零再用 Hardy 空间。现证最后一个反过来支配第一个。

按 02 角表示，$v$ 在每个质量上有整振幅 $B_{m,j}(E)$，定义同定宽稿 (4)。若 $\widehat h_{v,v}$ 支在 $s\le b$，则下半面延拓为
$$
        \sqrt{2z}\, z^l(z-ia)^n B_{m,j}(M+z^2),\quad
        l=|j-m|,\quad n=|j+m|,\quad a=\sqrt{2M}.
$$
此延拓可逐质量角行认同。事实上定宽稿 (4) 已给在某个有限上端下的这份延拓，乘去指数后是下半面 Hardy 函数，或用逐行多项式增长和边值唯一性。由 Fourier 逆变换，对 $d>0$ 取 $z=-id$ 的模有上盖
$$
          \frac{e^{bd}}{\sqrt{4\pi d}}\,
                \|h_{v,v;m,j}(M,\cdot)\|_{L^2(dr)}.
$$
在 $E>M$ 取 $d=\sqrt{E+M}$。按 t16x 全角图，反向波 $v^\natural$ 在该行的模只须把上式左边除以 $\sqrt{2d}$，再乘
$$
                 \left(\frac{\sqrt{E-M}}{d+a}\right)^n\le1 .
$$
因此在 $R\le E<R+1,\ M\le\epsilon E$ 上，对全部行作平方和（可先放开动量角限制），有
$$
      \|\mathbf1_{\{R\le E<R+1,\ M\le\epsilon E\}}v^\natural\|
         \le C R^{-1/2}
            \exp\!\left(b_+\sqrt{(1+\epsilon)(R+1)}\right)\|v\|,
            \qquad b_+=\max(b,0),\quad R\ge1 .
$$
当 $\mathbf p/E$ 趋近某个单位方向时 $M/E$ 一致趋零。由 t16y 的反向零向增长，所有 $2\sqrt{q_v(n)}\le b_+$。这些上端的上确界即 $A$ 的上端，且非零。故 $b>0$，得 (4)。只在此最后一步用了 $v\in\mathscr B$。没有对任意输入从单独的逐质量 Fourier 支撑推出其属于 $\mathscr B$。

## 热磁点的额外条件

以 $\psi_s=e^{-sE}X(0)\Omega$ 表真热磁点，$s>0$。由 t16y [谱尾 (2)](../../../20261211-scale-rigidity/traceprobe/band.md)，有
$$
    \big\|\mathbf1_{p>b}\widehat k_{\psi_s}(p)\big\|
      \le C g_X(s)(1+b/\sqrt s)^{2\beta-1}e^{-b^2/(4s)}
                         \qquad(b\ge0).
$$
故 $k_{\psi_s}$ 在下半面全纯，并有
$$
 \boxed{\quad
   \|k_{\psi_s}(x-iy)\|\le
       C g_X(s)s^{1/4}(1+(y\sqrt s)^{-1/2})
             (1+y\sqrt s)^{2\beta-1/2} e^{s y^2},\qquad y>0 .
     \quad}                                                        \tag{5}
$$
正半轴按 $p/\sqrt s$ 分成宽度 $(1+y\sqrt s)^{-1}$ 的小段，段内 $e^{yp}$ 至多变化 $e$ 倍。Cauchy 逐段付宽度平方根，对 $yp-p^2/(4s)$ 配方后，宽度一的区间内有 $O(1+y\sqrt s)$ 段。故在原幂 $2\beta-1$ 上加 $1/2$。负半轴用一次 Cauchy 给 $C y^{-1/2}g_X(s)$。没有额外损失高斯指数。由 (2) 及下半面延拓，
$$
     U(iy)^* k_{\psi_s}(-iy)
       =\sqrt{-2iy}\ e^{s y^2} e^{-s M}\Phi ,
                                                                  \tag{6}
$$
在 $m=j=0$ 的单磁行上按角测度归一的常数列 $\Phi$ 解释。这里 $h$ 的振幅为 $\sqrt{2r}e^{-s(M+r^2)}\Phi$，负轴取下侧值。可先以质量正紧段内的单行测试，并将高斯去增长后在任意有限高条带用边值唯一性，得 (6)。此式提供在输出空间上与 (5) 相配的非零下盖。

[移动带的抽象反测](../stationary/arrival.md)说明只验上半面输入与实参数型族会多出内速度小于一的模型。这里还要求真实磁波的四项和满足 (3)、(5)。未得由此强制等号的全空间定理。
