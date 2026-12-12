# 允许正缺口的单窗判据

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 用[长度平方余项 (1)–(4)](virial.md)、[实预解角矩 (1)–(7)](resolvent.md)、02 的[单磁范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)、[原格回归平衡 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)及其候选前件。采用 03 端反馈的带参数放宽形式。以下全部只取 $q=1$。沿用余项稿的记号，$X=\Lambda^2$ 是内部长度平方算子，$Y$ 表实际磁切线。

## 判据

若存在一个固定 $c>0$，使每条实际切线上
$$
               \boxed{\quad D\le4L_*+(1-c)\frac{D^2}{4A},\quad}      \tag{1}
$$
则 Comparator C 成立。$A=\int(1+N^2)^{-3}d\rho$，$D$ 是预解窗的质量导数平方积分减去真面角矩极限。$L_*$ 是全内部空间的一份非负平方余项。这允许 $D>0$。式 (1) 未证。

为避免不同单位混用，用下标 $2$ 表 02 稿。两稿的对应为
$$
         N_2=A,\qquad \delta_2=d,\qquad
         e_2=e/4=D/(4A),\qquad E_2=L_*/A+e_2^2 .
$$
最后一式也可直接用 02 稿的 $\xi_2,W_2$ 核验。$\|\xi_2\|^2=A$，$\langle\xi_2,W_2\rangle=-A e_2$，$L_*=\inf_t\|W_2-t\xi_2\|^2$。故 (1) 等价于 $e_2+c e_2^2\le E_2$。若 C 失败，02 [原格回归平衡 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)给出非固定集上的正测度 $m$，有
$$
                   0<\int e_2\,dm=\int E_2\,dm<\infty ,
$$
两项均绝对可积。因此 $c\int e_2^2\,dm\le0$，与首个严格不等式矛盾。这个归约直接使用 02 的同一份回归测度，允许总质量无穷。实际上只需在该测度几乎处处取得 (1)，甚至可把 $c$ 换为几乎处处严格正的可测函数。

## 只用磁列的写法

取 $T=N^2/(1+N^2)$、$Z=(1+N^2)^2(J^*XJ f_1)/4$，$f_1(N)=1/(1+N^2)$，$\omega=A^{-1}(1+N^2)^{-3}d\rho$。由[余项稿 (4)](virial.md)，$a=E_\omega T=d/3$，$b=E_\omega Z=k/(4A)$，$e_2=a-b$。则 (1) 等价于
$$
 \boxed{\quad
       E_\omega\left[(2T-\delta)^2-T+2(1+2T-\delta)Z\right]
                      +(1-c)(a-b)^2\ge0
                      \quad\text{对所有 }\delta\in[0,3].
       \quad}                                                       \tag{2}
$$
确实首项恰为 $(L_\delta-D/4)/A$，最小点 $\delta=2a+b$ 在 $[0,3]$。当 $c=1$，这个写法对未知长度算子的压缩只用线性配对。

再写 $B=B(1,N)$ 为[无接触公式](transfer.md)的完整转移系数，$B/4=-Z-2T$。则 (1) 还等价于
$$
     \boxed{\quad
        E_\omega |1+2T+B/4|^2\le
             E_\omega(1-T)+\operatorname{Var}_\omega B/16
                                       +(1-c)(a-b)^2 .
     \quad}                                                        \tag{3}
$$
因为 $L_*/A=\operatorname{Var}_\omega B/16+b-E_\omega Z^2$。去掉右侧方差项是更强的充分条件。两项非负余量各自的意义见余项稿 (4)。式 (3) 用到了 $B$ 自身，不能任意舍去一份与预解参数无关的接触项。

## 两枚真面读数

用[相位窗稿 (1)](phase.md)中无常数项多项式的原点测量，取 $f=f_1$，记
$$
   K=\|\Lambda J f\|^2,\qquad
   K_{12}=\Re\langle\Lambda J f,\Lambda J[f^2]\rangle,\qquad
   F_j=\int f^j\,d\rho .
$$
$K$ 为第一窗的真面二阶矩极限，$K_{12}$ 直接在同一极限中取两窗实交叉项，均用同一枚输入空间高斯。它们只用物理质量平方的预解算子及其平方。定义
$$
   \mathcal T=K_{12}-\frac{3F_4}{2F_3}K
                              -4F_5+F_4+\frac{3F_4^2}{F_3}.
$$
则
$$
   \boxed{\qquad
     \frac{\mathcal T}{F_3}=e_2-E_2=-\dot\nu,\qquad
     \text{式 (1)}\quad\Longleftrightarrow\quad
                      \mathcal T\le-\frac{c D^2}{16 F_3}.
   \qquad}                                                         \tag{4}
$$
点号在此为先对预解参数 $q$ 取 $q\partial_q$ 再置一。确实
$$
   \nu=1-qF_4/F_3+k/(2F_3),\qquad
       \dot k|_{q=1}=-2K_{12},
$$
用 $\dot F_j=-jq F_{j+1}$ 即得首个恒等式，余下用 02 范数稿 (1)。若 C 失败，按同一回归测度有 $\int |\mathcal T/F_3|\,dm<\infty$ 和 $\int(\mathcal T/F_3)\,dm=0$。要反证还需单侧约束。单有非严格的 $\mathcal T\le0$ 并未在这里给出充分性。
