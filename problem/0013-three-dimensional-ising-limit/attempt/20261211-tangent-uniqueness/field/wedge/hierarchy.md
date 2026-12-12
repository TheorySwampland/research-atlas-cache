# 消去任意固定级数项的平面速度

采用[三点树 (1)](tree.md)、[增添强源 (1)](exposure.md)、[临界角速度 (4)–(9)](motion.md)和 10 端[射线稿 (1)–(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md)的候选输入。$Q$ 为任一实际切线、任一固定正单位下的远端磁荷。$f$ 为同一平面上的光滑紧支非负密度，$f_s$ 为一份光滑流的质量推前，初速度为 $v$。$\mathscr D$ 表 $s=0$ 处的一阶导数。取正整数 $n$，定义
$$
 \begin{aligned}
  \lambda_j R&=\frac{(-1)^j}{j!}\,R^{(j)}(1),\quad
         \mathcal P_n=\sum_{j=0}^{n-1}\lambda_j,\\
  q_f(t)&=Q(\sqrt t f)/\sqrt t,\qquad T_n(f)=\mathcal P_n q_f,\\
  H_{2n+1}(f)&=T_n(f)-DT_n(f)[f].
 \end{aligned}
$$
特别 $T_1=Q$，$T_2=Q+H_3/2$ 是[五次包络稿](endpoint.md)中的 $T$。

## 固定阶数的结论

对每个固定的 $n\ge1$，有只依赖模型和 $n$ 的常数 $C_n$ 使
$$
 \boxed{\quad
        |\mathscr D T_n(f_s)|
             \le C_n \operatorname{Lip}(v)\, H_{2n+1}(f).
           \quad}                                                   \tag{1}
$$
对于 $v(x)=x$ 的伸缩，左侧在去掉绝对值后仍非负。用射线稿的伸缩与单位密度 $b_f,d_f$，(1) 在伸缩时就是
$$
       0\le \int_0^\infty e^{-u}\frac{u^{n-1}}{(n-1)!} b_f(u)\,du
           \le C_n \int_0^\infty e^{-u}\frac{u^{n-1}}{(n-1)!} d_f(u)\,du .
                                                                     \tag{2}
$$
所有强度、支撑和形状使用相同的 $C_n$。允许把 $f$ 乘任一正数，因而测试中的指数衰减尺度可以任意更换。若能取 $\sup_n C_n<\infty$，则可得 $b_f(u)\le C d_f(u)$ 对全部 $u>0$，见末节。下文只得固定阶常数。

## 实轴上消去前几项

按[实轴表示](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md#指数混合)，$q_f(t)=\int(1+t x)^{-1}\,d\rho_f(x)$，总质量 $|f|=\int f$。直接计算
$$
 \begin{aligned}
       T_n(f)&=\int\left[1-\left(\frac{x}{1+x}\right)^n\right]d\rho_f,\\
       H_{2n+1}(f)&=2n\int\frac{x^n}{(1+x)^{n+1}}\,d\rho_f,\\
       0\le|f|-T_n(f)&\le\int x^n\,d\rho_f=a_n(f)
                                        \le C_n\int f V_f^n .
 \end{aligned}                                                       \tag{3}
$$
最后一步是[三点树 (1)](tree.md#结论)。由第一式 $Q\le T_n\le n Q$。

还有逐坐标 GHS。对 $h,k\ge0$，
$$
            0\le DT_n(f)[h]\le |h|,\qquad D^2T_n(f)[h,k]\le0 .
                                                                     \tag{4}
$$
确实，$D_f q_f(t)[h]=DQ(\sqrt t f)[h]$ 是质量 $|h|$ 的正测度的 Laplace 变换。$\mathcal P_n$ 作用到指数上仅乘截断指数和。另一方面
$$
          R(t)=-D^2Q(\sqrt t f)[h,k]/\sqrt t
$$
完全单调，由[删根后的补图](endpoint.md#去掉三次项后的-ghs)及各删图指数本身的[完全单调性](../../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性)，也见 10 端[尾稿 (4)](../../../20261211-ising-c4-10-replica-coupling/tilt/tail.md#加一枚非负方向时的尾)。由于 $\mathcal P_n(tR)=\lambda_{n-1}R$，有 $-D^2T_n(f)[h,k]=\lambda_{n-1}R\ge0$。

记 $s_f(x)$ 为 $DQ(f)$ 的密度。逐点几乎处处有
$$
                1-DT_n(f)(x)\ge \frac{(1-s_f(x))^n}{n!}.
                                                                     \tag{5}
$$
对 $D_f q_f$ 的概率核，逐项用
$$
       1-e^{-u}\sum_{j=0}^{n-1}\frac{u^j}{j!}
          \ge (1-e^{-u})^n/n!
$$
再用 Jensen。标量不等式在零点等号，一阶导数比较只需 $u\ge1-e^{-u}$。也可在小窗中先平均再取 Lebesgue 点。以上均允许有界紧支非负面密度。

## 选取两份光滑子源

对光滑 $f$，$s_f$ 局部有连续代表。事实上沿平移量 $a$ 将 $s_f(\cdot+a)$ 改写成 $s_{f(\cdot+a)}$，在二者的源线段上积分二次导数。由上段完全单调性，
$$
          0\le-D^2Q(g)[h,k]
                   \le -D^3 Q(0)[g,h,k]\qquad(g,h,k\ge0).
$$
末式由三点直径核上盖。在一个固定紧集上，取 $k=|f(\cdot+a)-f|$ 后的上盖至多为 $C_f |a|\int h$，因 $K$ 面内局部可积。于是平移差在局部本性上确界下为 $O(|a|)$，磨光后取极限得到连续代表。

取光滑 $0\le\chi\le1$，在 $\operatorname{supp} f$ 上，当 $s_f\le1/4$ 时为零，当 $s_f\ge3/4$ 时为一。记 $A=\chi f$，$B=f-A$。断言
$$
              Q(B)+E_{2n+1}(A)\le C_n H_{2n+1}(f).
                                                                     \tag{6}
$$
由[速度稿 (4)–(5)](motion.md#一阶响应给出的切割)的同一证明，$V_A(x)\le C(1-s_f(x))$ 在 $A$ 几乎处处成立。对 $0\le g\le f$，(4) 沿有序线段给
$$
         H_{2n+1}(f)\ge T_n(g)-DT_n(f)[g] .
$$
先取 $g=\epsilon A$，由 (3)、(5) 得
$$
     H_{2n+1}(f)\ge
         \frac{\epsilon}{n!}\int A(1-s_f)^n
                         - C_n\epsilon^{2n+1} E_{2n+1}(A).
$$
取充分小的固定 $\epsilon$ 吸收。再对 $B$ 按[实源容量](../../../20261211-ising-c4-10-replica-coupling/tilt/envelope.md)取 $\nu\le B$，使 $|\nu|\ge c Q(B)$，$E_3(\nu)\le |\nu|$。对 $g=\epsilon\nu$ 用 $T_n\ge Q$ 及实轴三次估计，
$$
     H_{2n+1}(f)\ge
          \frac{\epsilon}{4^n n!}|\nu|-C\epsilon^3|\nu|.
$$
迭代选择只依赖 $n$ 及模型的小常数即得 (6)。

## 三标正测度的比较

记 $\mathscr D$ 对推前几何参数求导，取 $\operatorname{Lip}(v)\le1$。由 10 端[三标权 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)及[实速度 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)，
$$
 \begin{aligned}
     \mathscr D q_{f_s}(t)&= t R_{f,v}(t),\\
     R_{f,v}(t)&=\frac12\iiint a_v(x,y) f(x) f(y) f(u)
                              P_{xyu}(\sqrt t f)\,dx\,dy\,du,\\
     a_v(x,y)&=\frac{(v(x)-v(y))\cdot(x-y)}{|x-y|^2}.
 \end{aligned}
$$
当 $v(x)=x$，$a_v=1$，简记 $R_f$。它完全单调。一般 $|a_v|\le1$，故 $R_f\pm R_{f,v}$ 都完全单调。所需导数为
$$
                \mathscr D T_n(f_s)=\lambda_{n-1} R_{f,v}.
                                                                     \tag{7}
$$
这里可以先在固定平面光滑窗上对密度和强度同时求导，固定正实参数附近的指数矩足够。交换次序后仅需有限差分符号传递。相同公式用于 $A$。

先看 $A$ 单独的导数。由完全单调性和 $t=0$ 处的解析性，
$$
     |\lambda_{n-1} R_{A,v}|
       \le\lambda_{n-1}R_A
       \le(-1)^{n-1}[t^{n-1}]R_A(t)
       =-\left.\frac{d}{ds}\right|_{s=0} a_n((e^s\cdot)_\# A)
       \le C_n E_{2n+1}(A).
                                                                     \tag{8}
$$
等号用 $\mathscr D q_{A_s}=t R_A$ 配对 Taylor 系数，末式用[三点树 (1)](tree.md)。

现把 $R_{f,v}-R_{A,v}$ 写成 $U_v(t)-t W_v(t)$。$U_v$ 取背景 $\sqrt t f$，将外面三份 $f$ 的乘积减去三份 $A$ 的乘积。$t W_v$ 取外面三份 $A$，将权改为 $P(\sqrt t A)-P(\sqrt t f)$。省略 $v$ 表示速度 $v(x)=x$。则
$$
   U\pm U_v,\quad W\pm W_v \quad\text{均完全单调},\qquad
            U(1/2)+W(1/2)\le C Q(B).
                                                                     \tag{9}
$$
$U$ 的完全单调性由三标本身给出，$W$ 的由[增添强源稿末节](exposure.md#强度平方下的完全单调余项)给出，且该稿 (1) 直接给 $W$ 的界。对 $U$ 而言，任一法向标在 $B$ 时用[端点上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)，第三枚普通标单独在 $B$ 时先把背景降到 $B/\sqrt2$，再用[第三标上盖 (8)](motion.md#两枚弱端点见到的强源)。两式都应用于 $A/\sqrt2,B/\sqrt2$，外部三份源只多付 $2^{3/2}$，此时 $s_{f/\sqrt2}\ge s_f$。取极限时可对固定一批光滑背景、可数正实参数并行抽取，正测度比较和完全单调性都保留。

对任意完全单调 $F$，有 $0\le\lambda_j F\le 2^j F(1/2)$，用 Laplace 变换或 Taylor 余项符号即可。约定 $\lambda_{-1}=0$，则 $\lambda_j(tW)=\lambda_j W-\lambda_{j-1}W$。由 (9) 得
$$
      |\lambda_{n-1}(R_{f,v}-R_{A,v})|
              \le C 2^n Q(B).
$$
与 (6)–(8) 合并得到 (1)。

## 分位点与阶数

当 $v(x)=x$，射线稿 (5) 给 $R_f(t)=\int e^{-t u} b_f(u)\,du$，$-2 q_f'(t)=\int e^{-t u}d_f(u)\,du$。按 (3)，$H_{2n+1}(f)=\lambda_{n-1}(-2q_f')$，故 (2) 成立。把 $f$ 改成 $\sqrt w f$，等价于两侧同时对密度使用核
$$
              \frac{w^n u^{n-1}}{(n-1)!}\,e^{-wu}.
$$
取 $w=n/u_0$，这是均值 $u_0$、方差 $u_0^2/n$ 的概率密度。两份被积密度连续可积，故此平均趋于它们在 $u_0>0$ 的值，远离 $u_0$ 时核的一致上盖趋零。若 (1) 有统一的伸缩常数，便得到分位点的速度上盖。

目前 (6)、(8) 均损失随阶数增长的常数。(9) 后面的指数损失本身较容易改成多项式。例如对 $n\ge2$，用 $e^{-u}u^{n-1}/(n-1)!\le C n^{-1/2}e^{-u/n}$ 得
$$
            \lambda_{n-1} U\le C n^{-1/2} U(1/n)\le C n Q(B),
$$
最后一步将 (9) 的缩放换成 $1/\sqrt n$。对 $tW$ 可保留两项之差。写 $p_j(u)=e^{-u}u^j/j!$，则
$$
            |p_{n-1}(u)-p_{n-2}(u)|\le C n^{-1} e^{-u/n}.
$$
事实上不带右侧指数时，$p_k$ 的最大值在 $k$，高度至多 $C/\sqrt{k}$。$p_{k-1}-p_k=p_k'$ 的极值位于 $k\pm\sqrt{k}$ 或端点，高度至多 $C/k$。加入指数时把变量改成 $(1-1/n)u$，两个系数共同多付至多 $e$，余差由 $p_{n-2}/n$ 上盖。因此
$$
      |\lambda_{n-1}(t W_v)|\le (C/n)W(1/n)\le C' Q(B),
$$
末式正是[增添强源 (1)](exposure.md)中与 $c$ 无关的部分。这个改进只针对保留的三枚标记所见的背景变化。

10 端后续[任意强度的多项式上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/hierarchy.md)已用改变分区与实轴插值，将整个速度常数压至多项式乘对数幂。
