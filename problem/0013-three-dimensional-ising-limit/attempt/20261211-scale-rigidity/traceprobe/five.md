# 五个模幂上的近共线强制二点幂律

取任一实际切线 $X$，$K(1)=1$，记 $X_{[s]}(x)=X(sx)/g(s)$，$g(s)^2=K(s)$。采用[盘外点 (1)–(4)](outlet.md)、[热时模极限 (1)](thermal.md)、[相反一端 (1)–(4)](arc.md)的候选前提。令 $\Delta_s$ 为时间零、空间中心零、半径 $s$ 的真实增广盘的模算子，$z_s$ 为相应的 02 [盘外远荷 (1)][dual]。$\psi_t=\Psi(it)$ 仍在原磁单位。记
$$
     Z_s(p)=\Delta_s^{1/4-p}z_s,\qquad N_s(p)=\|Z_s(p)\|^2,
                  \qquad 0<p<1/2 .
$$

## 只用循环中的五个数

在单位盘上设 $0<p\le1/8$，定义
$$
 \begin{gathered}
       V(p)=\Delta_1^p\psi_{\cot(2\pi p)},\\
       E_p(X)=N_1(p)\|V(p)\|^2-1\ge0 .
 \end{gathered}                                                     \tag{1}
$$
非负性来自[远荷恒等式 (4)](arc.md)，内积恰为一。$E_p$ 不依赖磁单位。

假设有一列 $p_n\downarrow0$，对 $j=1,\ldots,5$ 均有
$$
    \boxed{\qquad
          E_{j p_n}(X_{[\,2\pi p_n t\,]})\longrightarrow0
                              \qquad\text{对每个固定 }t>0 .
          \qquad}                                                   \tag{2}
$$
则 $K(r)=r^{-2d}$，$\alpha\le d\le\beta$。这里仅是在这枚切线上得到二点幂律。若以全部实际切线的上确界代替 (2) 的左边，则每枚切线各有自己的二点幂。后文[开端点的绝对超额](penalty.md)将其接到整场。

## 由同一小盘作五次测量

固定 $t>0$。令 $s=2\pi p_n t,\ p=p_n$，$t_j=s\cot(2\pi j p)$，于是 $t_j\to t/j$。将 (1) 用在 $X_{[s]}$ 上，由场及增广盘的长度换元，[盘外远荷 (1)][dual]给
$$
     N_s(jp)\|\Delta_s^{jp}\psi_{t_j}\|^2
          =1+E_{jp}(X_{[s]}),\qquad
     \langle Z_s(jp),\Delta_s^{jp}\psi_{t_j}\rangle=1 .             \tag{3}
$$
确实在 $X_{[s]}$ 单位，$Z_s$ 的向量变为 $g(s)Z_s$，磁点波则除以 $g(s)$。

由[相反一端 (2)](arc.md)及 $p^*_{\cot(2\pi jp)}=2jp$，$\|\Delta_s^{jp}\psi_{t_j}\|$ 一致有界。另有
$$
       \|{\bf1}_{\{\log\Delta_s<0\}}\psi_{t_j}\|
           \le \|\Delta_s^{-1/4}\psi_{t_j}\|
           \le C_t/g(s)=o(1).
$$
末步直接在 $X_{[s]}$ 用[热时模极限 (1)](thermal.md)，再将 $g(s) K_{X_{[s]}}(t_j/s)=K(t_j)/g(s)$ 换回。因此正谱半轴上已有共同正下盖，$\|\Delta_s^{jp}\psi_{t_j}\|$ 也有正下盖。由 (2)–(3)，$N_s(jp)$ 处在固定紧正区间。

近共线给
$$
       \left\|\Delta_s^{jp}\psi_{t_j}
                       -\frac{Z_s(jp)}{N_s(jp)}\right\|^2
                         =\frac{E_{jp}(X_{[s]})}{N_s(jp)}=o(1).
$$
在 $\log\Delta_s\ge0$ 一半施加收缩 $\Delta_s^{-jp}$。其余一半的 $\psi_{t_j}$ 已趋零，而 $Z_s(2jp)$ 在其上的范数至多 $\|z_s\|\le C/g(s)$，因为 $2jp<1/4$ 对最终各项成立。于是
$$
       \boxed{\quad \psi_{t_j}=\frac{Z_s(2jp)}{N_s(jp)}
                                    +o_{\mathcal H}(1).\quad}       \tag{4}
$$
这里没有让逆模幂直接作用在未控制的负谱误差上。

## 两份乘法关系

对 $1\le i,j\le5$，由 (4) 和谱演算，
$$
             K(t/i+t/j)
                  =\frac{N_s((i+j)p)}{N_s(ip)N_s(jp)}+o(1).
$$
故对正整数 $i,j,k$ 满足 $i+j,j+k\le5$ 有
$$
 K(t/i+t/j)\,K(t/(i+j)+t/k)
     =K(t/i+t/(j+k))\,K(t/j+t/k) .                                 \tag{5}
$$
只需 $i=j=1$ 且 $k=2,4$。第二种的总和为六。两边相消的 $N_s(6p)$ 由 (4) 的两窗配对已有共同上盖，无须在第六个指标另行检验近共线。

设 $F(u)=\log K(e^u)$，$b_k=2k/(k+1)$，写 $\nabla_a F(u)=F(u+\log a)-F(u)$。取 $i=j=1$ 而 $k=2,4$ 的 (5) 给
$$
           \nabla_{b_2}\nabla_{b_3}F
              =\nabla_{b_4}\nabla_{b_5}F=0 .
$$
四个数依次为 $4/3,3/2,8/5,5/3$。第一组的任一项同第二组的任一项都乘法独立，因为后者含因子五。$F$ 至多线性增长，故可作温和分布 Fourier 变换。两份乘子的共同实零点只有零，$\widehat F$ 支在此点，$F$ 必为多项式。增长及 $F(0)=0$ 给其为线性函数，严格滑动幂确定斜率范围。得结论。

上式实际只需 (2) 对可数稠密的 $t$ 共同成立，再由二点连续性延拓 (5)。若 (2) 对每个 $X$、每个 $t$ 沿不同的列成立，只要同一对 $X,t$ 的五个指标仍可共用该列，证明也完全保留。

[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
