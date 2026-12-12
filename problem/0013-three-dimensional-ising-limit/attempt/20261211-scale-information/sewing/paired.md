# 用确定的镜像对替代随机符号

ising-04，Lacia。用[稀疏实源](dilute.md)、[实窗相加 (2)–(3)](molecule.md)、[站镜奇投影 (1) 的磁版本](../../20261211-conformal-locality/fold/vector.md)及各自所列同题候选输入。模型和单位同[本组入口](README.md)。本页允许每个小胞的符号任意确定，特别可全部取正。这里不再要求单枚实窗 $f$ 的远磁荷为零。

## 读数

固定一枚实际体切线 $Z$，记 $L=L_Z$，$M(v)=E e^{Z(v)}$。$B=(0,1)^3$，$X=X^{[h]}$、$A_r$、$a_h$、$n$、$N$、$p_i$、$X_i$ 均同[稀疏稿](dilute.md#两个不同的单位)。特别 $X_i$ 恰有 $Z$ 的律，$N\asymp a_h^2 h^{-\epsilon}$，$t_h=a_h/N$，$s_h=N^{-1/2}$。取第一坐标的站镜 $\theta$，$\tau_y v=v(\cdot-y)$。反射作用到相对坐标中的窗。置
$$
     D=\lceil h^{-\gamma}\rceil,\qquad
     G_D=\tau_{D e_1}f-\theta\tau_{D e_1}f,\qquad
     U_D(v)=\tau_{D e_1}v+\theta\tau_{D e_1}v .
$$
各个模板为任意固定光滑紧支实窗。局部镜面对准每个 $p_i$，实际原格取站镜。两份窗的距离相对小窗宽度趋于无穷，相对网格中心间距趋于零。$\gamma,\epsilon$ 均固定充分小，具体选法见下文。

给定任意一张确定的符号表 $\xi_i\in\{-1,1\}$ 及固定 $s\in\mathbb R$，定义整组的归一实场倾斜
$$
       E_{s,\xi} H=
       \frac{E_X[H\exp(\sum_i \xi_i s X_i(G_D))]}
            {E_X\exp(\sum_i \xi_i s X_i(G_D))},\qquad
       \ell_s(v)=DL(s f)[v],\quad \Sigma_s=D^2\log M(s f).
$$
不动原模型，只对零场律取这些比值。令 $v,w$ 为固定实窗，要求 $\ell_s(w)=0$，定义
$$
        Y_h(v)=t_h\sum_i X_i(U_D(v)),\qquad
        W_h(w)=s_h\sum_i X_i(U_D(w)).
$$
每个位置内部的两个符号在背景中相反，在所读线性和中相同。

## 结论

若 $F$ 只读与 $\overline B$ 保持固定正距的外区，$E_X|F|^2$ 一致有界，可取 $F=1$，则
$$
  \boxed{\quad
        E_{s,\xi}[F e^{Y_h(v)+W_h(w)}]
           = e^{\Sigma_s(w,w)}\, E_X[F e^{2\ell_s(v)X(\mathbf1_B)}]
                                  + O(h^\delta)
       \quad}                                                       \tag{1}
$$
对某个 $\delta>0$ 成立。误差对全部符号表、$s$ 在任意固定紧区间、各窗在固定有限维有界集且满足约束时一致。不同实参数的混合矩也有一致正幂误差，可用下文的有限差分。相较[随机符号版 (1)](dilute.md)，这里既无符号概率例外，也不用从线性读数中扣掉每处的确定位移，原因是单对上有自旋翻号与镜像的联合对称性。

特别令 $V f=-3 f-x\cdot\nabla f$。若 $Z$ 没有尺度律，用[实窗稿 (1)](molecule.md)取一枚 $\int f=L(f)=\ell_1(f)=0,\ \ell_1(Vf)=1$ 的固定实窗。则对 $s=1$ 和**所有**符号表，
$$
 \boxed{\begin{aligned}
      \operatorname{Var}_{1,\xi}\!\left(\sum_i X_i(U_D(f))\right)
                              &=N\big(2\Sigma_1(f,f)+o(1)\big),\\
      \operatorname{Var}_{1,\xi}\!\left(\sum_i X_i(U_D(Vf))\right)
                              &=\frac{N^2}{a_h^2}
                                \big(4E_X X(\mathbf1_B)^2+o(1)\big).
 \end{aligned}}                                                     \tag{2}
$$
$\Sigma_1(f,f)>0$，因为实倾斜与原律等价，而非零固定窗的方差由正谱下盖严格为正。两种系数都一致离零，方差的比是 $h^{-\epsilon}$ 量级。在未倾斜的原场下两者方差皆为 $O(N)$，因每一半的模板单独零质量，用[随机背景判据 (4) 后](quenched.md#两个线性方差的极限)的两次差分。异胞时四个模板中心距均与格心距可比，同胞内只需 Cauchy。

## 一对的静态分解

在 $Z$ 单位下，远磁荷 $L(\xi sG_D)=0$，因为 $G_D$ 对镜面为奇。对任意 $v$，联合翻号与镜像保持倾斜律，故
$$
 \begin{aligned}
   D\log M(\xi sG_D)[U_D(v)]&=0,\\
   D^2\log M(\xi sG_D)[U_D(v),U_D(v)]&=
                      2\Sigma_s(v,v)+O(D^{-2a}),\\
   DL(\xi sG_D)[U_D(v)]&=2\ell_s(v)+O(D^{-2a}).
 \end{aligned}                                                      \tag{3}
$$
第二、三式用[远隔相加 (3)](molecule.md)，只在静态实指数上插入至多两枚固定磁窗，误差 $O(K_Z(D))$。$L$ 奇，导数在两种符号下相同。该相加证明还给 $L$ 对两半模板中任何固定有限组实参数的各阶导数在有界集上一致有界，与 $D$ 无关。$\log M$ 同样成立。

## 只对纯背景用镜奇幂

为比较 (1)，置
$$
 \begin{aligned}
       z_i&=\xi_i sG_D+t_h U_D(v)+s_h U_D(w),\\
       T_i&=e^{X_i(z_i)}/M(z_i),\qquad
       T_i^0=e^{\xi_i s X_i(G_D)}/M(s G_D),\\
       T'_i&=e^{X_i(2t_h\ell_s(v)\varphi)}/M(2t_h\ell_s(v)\varphi),
 \end{aligned}
$$
其中 $\varphi$ 是固定的光滑紧支体概率窗。在 $1/n\le \rho\le1$ 的固定小比例处取外缓冲，写
$$
        \tau=Dh/\rho,\qquad d_\rho=A_\rho/A_{Dh}
                                      \lesssim D^b A_\rho/a_h .
$$
按滑动幂还有 $d_\rho\gtrsim\tau^b$。$T_i^0$ 的翻号奇部也对站镜为奇，故其外条件期望有[磁镜奇上盖](../../20261211-conformal-locality/fold/vector.md) $C\tau d_\rho$。翻号偶部减均值的外条件期望有[偶融合上盖](../../20261211-tangent-uniqueness/fk/fusion.md) $C\tau^\eta d_\rho^2$。取 $\eta\le1-b$ 并同时不超过有号投影的误差幂，则 $\tau d_\rho\le C\tau^\eta d_\rho^2$。因而
$$
            |E_X[T_i^0-1\mid\text{外部}]|\le C\tau^\eta d_\rho^2 .   \tag{4}
$$
这一步保证每处的符号根本不需随机。只用磁荷为零的一般奇投影时，所给余项是 $\tau^\eta d_\rho$，不够用于这里的点数。

对 $T_i-T_i^0$ 与 $T'_i-1$ 只用普通有号投影。两者均值为零，一次范数至多 $C s_h$。在 $Z$ 单位中远磁系数之差由 (3) 至多 $C(s_h D^{-2a}+s_h^2)$，此处用 $\ell_s(w)=0$。两处用同一个中心和同一缓冲，首项除了该系数只付 $C A_\rho/a_h$。故
$$
 \begin{aligned}
  |E_X[T_i-T'_i\mid\text{外部}]|
         &\le C\big[\tau^\eta d_\rho^2+
            s_h\tau^\eta d_\rho+
              (s_h D^{-2a}+s_h^2) A_\rho/a_h\big],\\
  |E_X[T'_i-1\mid\text{外部}]|
         &\le C\big[t_h A_\rho/a_h+t_h\tau^\eta d_\rho\big] .
 \end{aligned}                                                      \tag{5}
$$
与[稀疏稿 (3)](dilute.md)相同，所有缓冲估计可先在原格做，固定 $h$ 及各个拟用几何后再按投影公式传切线。这里站镜在每处都可精确实现，固定 $h$ 时 $D$ 有限，传递不要求格误差随 $D$ 一致。

选 $\gamma>0$ 充分小，随后选 $\epsilon>0$ 更小，使
$$
           l=1-\gamma-(2b+\epsilon)/3>0,\qquad
      2b\gamma+\epsilon<\eta l,\qquad \epsilon<4a\gamma .            \tag{6}
$$
于是 $\tau\le Dhn\lesssim h^l$。把 (5) 第一行乘 $N$ 并除以 $\rho^{-2b}$，四项依次至多常数乘
$$
 h^{\eta l-2b\gamma-\epsilon},\qquad
 h^{\eta l-b\gamma-\epsilon/2},\qquad
 h^{2a\gamma-\epsilon/2},\qquad h^a .
$$
因此第一行至多 $C h^{\delta_0}N^{-1}\rho^{-2b}$，第二行至多 $C N^{-1}\rho^{-2b}$。按[稀疏稿 (4)](dilute.md)的子集缓冲及最近距离乘积求和，
$$
       E_X[F\prod_i T_i]=E_X[F\prod_i T'_i]+O(h^{\delta_0}) .
$$
以 $v=w=0$ 使用，得到 $\prod T_i^0$ 的期望为 $1+O(h^{\delta_0})$。参照乘积趋于 $e^{2\ell_s(v)X(\mathbf1_B)}$，固定有限次范数内有正幂误差，见[稀疏稿的参照乘积](dilute.md#参照乘积及归一常数)。

最后由 (3) 的第一、二行，
$$
   \sum_i\big(\log M(z_i)-\log M(sG_D)\big)
        =\Sigma_s(w,w)+ O(D^{-2a}+N s_h^3+ N t_hs_h+N t_h^2).
$$
所有误差均为正幂，证完 (1)。在任一固定有限维读数的矩母函数上，实参数盒稍加大后顶点值一致有界，因而全部固定阶导数在原盒内一致有界。对外部读数先用 $|F|$ 作同一估计。固定阶差分取步长为 $h$ 的足够小正幂，即得各固定阶矩的同类误差。对数或协方差只在零参数处分解固定乘积即可。

本页没有证明 (2) 在模型中不可能。有关判据见[原格单对与阵列](susceptibility.md)。
