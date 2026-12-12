# 保留真输入时改变第二层的熵代价

ising-04，Lacia。固定题定三维最近邻临界自由态及[两套原格单位](stable.md)。用[奇偶系数 (1)–(3)](gain.md)、[同一输入上的三阶响应 (1)–(4)](response.md)及其候选前提。这里考察任意条件改律，允许第二层不再是 Gibbs 律。原 t13s 的[高斯报告精确边际](../../20261211-tangent-uniqueness/higher/sinkhorn.md)在两份边际都给定时作熵优化。本页只固定一个原格边际，取场律弱收敛下的变分代价。

## 归一

记 $\mathbb P_N$ 为先采真自旋 $\xi$ 再按[单向实源 (1)](stable.md)的 $w=0$ 采 $\tau$ 的联合律。参数 $s,r,k$ 仍可沿 $N$ 变化，$0<c_0\le k\le C_0$。在 $D=(-1,1)^3$ 内读两份场
$$
              A(x)=\xi_{\lfloor Sx\rfloor}/g_S,\qquad
              T(x)=Z(x)/\gamma_1
                =\frac{a}{b\gamma_1}\frac{\tau_{\lfloor Rx\rfloor}}{g_R}.
$$
定义
$$
       l_N=\frac{kN^3}{a^2},\qquad
       t_N=\frac{\gamma_1^2}{\gamma_2}l_N,\qquad
       I_N(Q)=\frac{D(Q\Vert\mathbb P_N)}{t_N}
               \quad\text{若 }Q_\xi=(\mathbb P_N)_\xi .
$$
不保留第一层原边际时置 $I_N=+\infty$。$t_N\asymp N^3/a^2\to\infty$。单位可在格上按[奇偶系数 (3)](gain.md)计算，不依赖实际抽出的图样。全篇中 $T$ 是这个读出单位，另需比较的真实自由态将在[部分运输](partial.md)中单列。

取一条 $A$ 收敛至 $X$ 的子列。按 $H^{-13}_{\rm loc}(D)$ 的弱律收敛讨论两份场，下面说明所用紧性。对任一以 $X$ 为第一边际的目标联合律 $\Pi$，极限代价为
$$
        \boxed{\qquad
          I(\Pi)=\frac12 E_\Pi\|Y-X\|_{L^2(D)}^2.
        \qquad}                                                      \tag{1}
$$
$Y$ 指目标的第二分量。差不是平方可积函数时把范数置为无穷。精确含义是

* 若在 $Q_N$ 下 $(A,T)\Rightarrow\Pi$，则 $\liminf I_N(Q_N)\ge I(\Pi)$。
* 若 $I(\Pi)<\infty$，可在实际格上选 $Q_N$，第一层边际精确保留，$(A,T)\Rightarrow\Pi$，且 $I_N(Q_N)\to I(\Pi)$。
* $\sup_N I_N(Q_N)<\infty$ 时两份场自动联合紧。第一层取定题设格序即可，第二层容许任意依赖整份 $\xi$ 的变换。

没有要求 $\xi$ 在 $D$ 外的资料独立，也没有先对两条候选切线的二点作同一性假设。此结果不保证 $Q_N$ 的第二层精确给定微观边际。相反，(1) 对不少第二边际已经是无穷。

## 条件指数与小偏置

对 $f\in C^\infty_c(D)$ 置
$$
  L_N(f;\xi)=
    \frac1{t_N}\log E_{\mathbb P_N}
                \left[e^{t_N(T-A)(f)}\mid\xi\right],\qquad
  h_f=\frac{\gamma_1}{\gamma_2} f.
$$
因为 $t_N/\gamma_1=l_N\gamma_1/\gamma_2$，在给定 $\xi$ 后按上式指数倾斜，只把格上第二层换成附加源 $h_f$。故
$$
 \begin{aligned}
 L_N(f;\xi)
     &=\int_0^1\left[\frac1{\gamma_1}M_{u h_f}(f)-A(f)\right]du
                 =\frac12\|f\|_2^2+O_{L^2}(N^{-\eta}),\\
 E_{h_f^N/a}\big[(T-A)(g)\big]
     &=\langle f,g\rangle_{L^2}+O_{L^2}(N^{-\eta}),\\
 \operatorname{Var}_{h_f^N/a} T(g)
     &=t_N^{-1}\big(\|g\|_2^2+O_{L^2}(a^{-2})\big).
 \end{aligned}                                                       \tag{2}
$$
误差都在给定内紧集、固定有界的 $C^8$ 集上先取 $f,g$ 的上确界。外层 $L^2$ 只对真实 $\xi$，上盖直接来自[三阶稿 (1)](response.md)。记这个条件新核为 $K_{N,f}$，原核为 $K_{N,0}$。同一输入下的精确似然比给
$$
 t_N^{-1}D(K_{N,f}\Vert K_{N,0})
  = E_{K_{N,f}}[(T-A)(f)]-L_N(f;\xi)
                 =\tfrac12\|f\|_2^2+O_{L^2}(N^{-\eta}).             \tag{3}
$$
只用有限个被倾斜的格胞，允许 $f$ 在给出 $\xi$ 后再选。

## 任意改律的下盖和紧性

取任意含零的有限实测试表 $f_1,\ldots,f_m$。由给定 $\xi$ 后的相对熵变分不等式和最大值的指数至多为指数和，
$$
 I_N(Q)\ge
 E_Q\max_j\{(T-A)(f_j)-L_N(f_j;\xi)\}-\frac{\log m}{t_N}.
                                                                    \tag{4}
$$
确实，若最大值写作 $H$，则 $E_Q\exp(t_N H-\log(dQ/d\mathbb P_N))\le E_{\mathbb P_N}e^{t_N H}\le m$，再用 Jensen。若某一正项未预知可积，可先截断。由第一层边际严格保留，(2) 可直接代入 (4)，不需要在 $Q$ 下重证屏蔽。用非负连续最大值的弱极限下半连续性，再在 $\mathcal D(D)$ 中取可数稠密族逐次添入，得
$$
       \liminf_N I_N(Q_N)
        \ge E_\Pi \sup_f\{(Y-X)(f)-\tfrac12\|f\|_2^2\}
        = I(\Pi).
$$
最后等式逐分布成立。若上确界有限，对每个实测试的全部实倍数优化即得 $L^2$ 有界作用，再用 Riesz 表示及光滑窗在 $L^2$ 中稠密。

为说明自动紧性，先用 $0,f,-f$ 于 (4)。对支在固定内紧集且 $\|f\|_{C^8}\le1$ 的各窗，
$$
                E_Q |(T-A)(f)|\le C+I_N(Q) .
$$
同一窗口的 $E|A(f)|$ 有统一上盖。取可数光滑内截断穷尽 $D$，各截断后的场看成固定大环面上的分布。第 $n$ 枚 Fourier 系数的一阶绝对矩至多 $C(1+|n|)^8$，常数可依截断。由于 $\sum_{n\in\mathbb Z^3}(1+|n|)^{-12+8}<\infty$，局部 $H^{-12}$ 范数的一阶均值有界。用 $H^{-12}$ 到 $H^{-13}$ 的紧嵌入逐片取对角即可。$A$ 的原格弱场收敛也自动给出此空间中的弱收敛。负阶数只为简化统一拓扑。

## 取到代价

先设目标为 $Y=X+H$，$H$ 为随机光滑窗，取值在固定内紧集上一个有界 $C^8$ 集，允许依赖 $X$。将 $A$ 与 $(X,H)$ 耦合至 $A\to X$ 依概率。可在上述可分完备的局部负阶空间用 Skorokhod 表示，再按极限 $X$ 补齐 $H$、按 $A$ 补齐真实 $\xi$。取给定这些变量的第二层核为 $K_{N,H}$。抛去辅助变量得到 $Q_N$，第一层边际仍是原律。按 (2)，有限组测试下 $T-A-H$ 在均方趋零。给定 $\xi$ 时对核的混合用熵凸性，(3) 给
$$
                 \limsup_N I_N(Q_N)\le \tfrac12 E\|H\|_2^2 .
$$
于是有紧性和所需弱收敛，下盖使上式取等。

一般有限代价时，$H=Y-X\in L^2(D)$ 几乎必然且有二阶矩。取一列由实紧内光滑窗组成的 $L^2$ 正交基，投前 $m$ 个系数并将系数向量径向截断至半径 $m$，得 $H_m$。则 $E\|H_m-H\|_2^2\to0$。对每个固定 $m$ 先用上段，取一条充分慢的 $m(N)\to\infty$ 对角列即可。这里在每张原格上只使用了原来的单向模型和给其第二层附加实源的混合。

## 更细的一项

对固定输入，以 $M_0$ 而非其主项作中心，有
$$
 \begin{split}
  F_N(h)&=l_N^{-1}\log
       E_{K_{N,0}}\exp\{l_N(Z(h)-M_0(h))\}\\
   &=\frac{\gamma_2}2\|h\|_2^2+
    \frac1{a^2}\left(
       \frac{\gamma_3}{6}A(h^3)+\frac{\gamma_4}{24}\int h^4\right)
                       +O_{L^2}(a^{-2}N^{-\eta}).
 \end{split}                                                       \tag{5}
$$
由[三阶式 (2)](response.md)沿射线积分。此处 $M_0(h)$ 是把 $h$ 当测试窗，不是改变偏置。限制于固定紧内实正交归一窗组的有限维张成，余项及前两次导数的上盖在每个固定球上一致。对该组，令 $y$ 为想要指定的 $E_Q[Z(f)-M_0(f)]$ 向量。在此仅给定一份 $\xi$，对第二层的核取约束相对熵下确界。用 $h_y=y\cdot f/\gamma_2$，则
$$
 \begin{split}
  \frac1{l_N}\inf D(Q\Vert K_{N,0})
    =\frac{|y|^2}{2\gamma_2}
      -\frac1{a^2}\left(
        \frac{\gamma_3}6 A(h_y^3)+\frac{\gamma_4}{24}\int h_y^4\right)
      + O_{\Pr}(a^{-2}N^{-\eta'}).
 \end{split}                                                       \tag{6}
$$
在 $y$ 的任意固定球上，此结论以趋一的输入概率同时成立。确实 $F_N$ 的 Hessian 在足够大的固定球上依概率一致为 $\gamma_2 I+O_{\Pr}(a^{-2})$，且零点梯度为零。对该球内部的 $y$ 范围，极小化 $F_N(h)-y\cdot h$（用窗组坐标）得内点 $h=h_y+O_{\Pr}(a^{-2})$。用对应的指数倾斜精确实现均值，熵不等式取等，移回 $h_y$ 的代价为 $O_{\Pr}(a^{-4})$，得 (6)。例外图样未承诺每个目标均值都可行。不同于 (1) 的宏观读法，此次未把 $M_0$ 换成 $\gamma_1 A$。

**后续。** [部分运输](partial.md)把 (1) 放回原格，只在一次固定正质量的配准上要求 $O(t_N)$ 熵代价。仍须为有此性质的改律找到原格构造。
