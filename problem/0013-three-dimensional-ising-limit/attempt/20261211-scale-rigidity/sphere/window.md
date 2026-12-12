# 反向平方根增长的临界时间窗

这是独立的一维构造。采用 $\widehat f(E)=\int e^{itE}f(t)\,dt$。给定 $L>0,\ 0<\tau<1$，对充分小的 $s>0$ 存在复 Gevrey 窗 $f_s$，支紧含于 $(-s,s)$，且对任一预定 $1/2<\alpha<1$ 可使
$$
 \boxed{\begin{aligned}
    &\widehat f_s(E)\to1\quad(E\text{ 固定}),\\
    &|\widehat f_s(E)|\le C e^{-c (sE)^\alpha},\\
    &|\widehat f_s(-E)|\le C
               \exp\left(\frac{\pi L}{2\tau s}
                          -2\sqrt{L E}-c(sE)^\alpha\right)
                    \qquad(E\ge0).
 \end{aligned}}                                                     \tag{1}
$$
常数允许依赖 $\tau,\alpha$。正负半轴的估计故意不对称。首要用途是[真菱形图][ball]第二槽，其精确门槛随 $\tau\uparrow1$ 趋于 $L$。

## 规定零点的连续密度

上半平面取主平方根，写
$$
       H(z)=\sqrt{1+1/z}-1/\sqrt z
          =1/(\sqrt{1+1/z}+1/\sqrt z).
$$
两个分母项的实部非负、虚部非正，因此和的模不小于差的模，两者乘积一，$|H|\le1$。实轴定义 $d\nu(u)=\Re H(u+i0)du/\pi$，即
$$
      \pi\,d\nu/du=
       \begin{cases}
          \sqrt{1+1/u}-1/\sqrt u,& u>0,\\
          0,&-1<u<0,\\
          \sqrt{1+1/u},&u<-1 .
       \end{cases}
$$
以无穷远的对称截断定义势
$$
        V(z)=\lim_{T\to\infty}\int_{-T}^T
                       \log|1-z/u|\,d\nu(u) .
$$
它在整平面连续。确实与常密度 $1/\pi$ 之差在无穷远为 $O(|u|^{-1/2})$，常部一阶项抵消，有限处只有可积对数。上半平面 $\partial_y V(x+iy)=\Re H(x+iy)$，由 Poisson 积分即得。因而 $\partial_x V=\Im H$，至多相差实常数。这常数为零，因为 $z=iy$、$y\to\infty$ 时常密度对 $\partial_x V$ 贡献零，密度差的绝对贡献至多 $C y^{-1/2}$，且 $\Im H(iy)\to0$。取边界值得
$$
 \boxed{\begin{aligned}
     V(x)&=0,\\
     V(-x)&=-2\sqrt x+\int_0^{x\wedge1}\sqrt{1/t-1}\,dt
               \le\min(0,\pi/2-2\sqrt x) \qquad(x\ge0),\\
     V(z)&\le|\Im z|.
 \end{aligned}}                                                     \tag{2}
$$
第二式中的 $\pi/2$ 是完整积分值。第三式由上下反射和 $0\le\partial_y V\le1$ 在上半平面得到。

## 离散化

任取实数 $N\ge1$，正、负半轴分别从零向外，在 $N\nu$ 的累计质量 $j-1/2$ 处各取一枚零点，$j=1,2,\ldots$。记所得计数测度为 $\nu_N$。则每侧区间的质量误差至多一，任一零点绝对值至少 $\pi/(2N)$。取规范积
$$
        B_N(z)=\lim_{T\to\infty}
             \prod_{u\in\operatorname{supp}\nu_N,\ |u|\le T}(1-z/u).
$$
这里以对称截断配平一次项。的确 $\sum_{|u|\le T}1/u$ 有极限且模至多 $C N$。与连续密度比较时在 $|u|\ge1/N$ 对 $1/u$ 分部，误差至多 $C N$。连续密度在零附近为 $O(\sqrt{|u|})$，无穷处常部相消。又 $\sum 1/u^2\le C N^2$。故该积局部一致收敛且 $B_N(z)\to1$ 当 $N|z|\to0$。

所需统一上盖是
$$
         \log |B_N(z)|\le N V(z)+C\log(2+N|z|).                     \tag{3}
$$
把实轴上 $|u|\le1/N$ 或 $|u-z|\le1/N$ 的部分先删去。这两段中计数质量有界，离散对数的正部由零点距原点的下盖控制，至多 $C\log(2+N|z|)$。连续项取负部也至多同量，因 $N\,d\nu/du\le N/\pi$，放大 $N$ 倍后只须积固定长度上的对数奇性。在余下至多三段对误差测度分部，端点代价同阶，且
$$
     \int_{\{|u|,\,|u-z|>1/N\}}
                  \frac{|z|}{|u|\,|u-z|}\,du
                       \le C\log(2+N|z|) .
$$
最后一式在 $|u|>2|z|$ 积平方倒数，其余按两分母哪个较小分开即得。这证明 (3)，允许零点处左边为负无穷。

## 还原物理时间

取 $s'=\tau s,\ N=L/s',\ z=(s')^2 E/L$，则 $N|z|=s'|E|$。由 (2)–(3)，$E\mapsto B_N(z)$ 是指数型 $s'$ 的整函数，满足
$$
        |B_N(z)|\le C (2+s'|E|)^C e^{s'|\Im E|}.
$$
在正实轴没有指数代价，在负实轴可再乘 $\exp(\pi L/(2s')-2\sqrt{L|E|})$。由一维 Paley–Wiener，它是一份支在 $[-s',s']$ 的紧支分布的 Fourier 变换。选一枚总质量一、支在 $(-1,1)$ 的实 Gevrey 窗 $\eta$，其 Fourier 变换有 $e^{-c|E|^\alpha}$ 型上盖。取
$$
       \widehat f_s(E)= B_N((s')^2 E/L)\,
                         \widehat\eta((s-s') E/2).
$$
卷积后有严格支撑余量和所需正则性。按 $s|E|$ 吸收固定多项式，得 (1)。

## 指数常数的必要性

若保留第一行的逐点收敛和正轴一致有界，负轴的代价 $\exp(A/s-2\sqrt{LE})$ 不可能有 $A<\pi L/2$。采用[常权时间图 (3)](../traceprobe/tiny.md#辅助常权)的显式计算，取 $2A/\pi<\lambda<L$ 且 $\lambda>0$，选非零实 $g\in C_c^\infty(\lambda,L)$。令 $v(E)=\int g(h)J_0(2\sqrt{hE})\,dh$。它在正轴二次可积且与常权 $\lambda$ 带正交。在负轴 $|v(-E)|\le C e^{2\sqrt{L'E}}$，其中 $\sup\operatorname{supp}g<L'<L$。整个函数增长至多 $C e^{C\sqrt{|E|}}$。因此 $\widehat f_s(E)v(E)$ 是支在 $(-s,s)$ 的时间窗的 Fourier 变换。具体可先用支撑半径严格小于 $s$ 的 $f_s$ 的整函数界，乘 $v$ 后指数型仍小于 $s$，实轴快降，应用二次 Paley–Wiener 和实轴所有阶矩可积即可。于是常权时间图有向量
$$
      \big(\widehat f_s(E)v(E),
            e^{-\pi\lambda/(2s)}\widehat f_s(-E)v(-E)\big)
                           \longrightarrow (v,0) .
$$
这与该图投影的强极限矛盾。故 (1) 在指数主阶上已达最优。

[ball]: ../../20261211-ising-kac-fold/mellin/ball.md
