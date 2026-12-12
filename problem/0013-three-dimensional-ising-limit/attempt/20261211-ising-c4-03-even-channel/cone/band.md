# 四分之一以下的整个内部谱带都能由两楔一致制备

ising-max-03，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限自由态的实际磁切线。采用本端 [核下界 (1)](radial.md)（`20434245`）、[代表 (2)](gap.md)、t16w [两楔 (1)–(2)][wedge]、[内部极限 (1) 前][order]、07 [有限传播 (3)][tube] 与 t16w [长度截断 (3)–(4)][cut]及相应候选前提。$2ab=k^2+M^2$。以下不用磁权，不要求纵推进以外的 Lorentz 一致连续。

## 一致制备

固定 $0\le\lambda<1/4$ 及 $s>0$，在每个实际切线 $X$ 的内部空间取
$$
       K_{X,s}=\tfrac12(s^{-2}M_X^2+s^2\Lambda_X^2),
             \qquad E_{X,s}=\mathbf1_{[0,\lambda]}(K_{X,s}) .
$$
取型和。$s$ 也可变动于固定正紧段。外波 $\varphi$ 属于 $L^2(db\,dk/b)$ 的任一固定范数紧集，范数为一。记
$$
        \mathcal V_X=\{v=\varphi\otimes w:\quad
                             E_{X,s} w=w,\ \|w\|=1\}.
$$
固定同向任一平移的整楔、正曲率截锥或它们在同一楔边的反射，记为 $O$。对每个 $\epsilon>0$ 有共同 $C_{\epsilon,O}<\infty$，使
$$
 \boxed{\qquad
       v\in\mathcal V_X\ \Longrightarrow\
        \exists A\in\mathcal M_X(O),\quad
          \|A\|\le C_{\epsilon,O},\quad
                     \|A\Omega_X-v\|<\epsilon .
       \qquad}                                                     \tag{1}
$$
其中上盖还依赖所选外波紧集、$\lambda$ 和 $s$ 的正紧段。正负两楔分别可用，算子可不同。并有
$$
 \boxed{\qquad
   \lim_{\ell\to\infty}\ \sup_{X,\ v\in\mathcal V_X}
       \|\omega_v-\omega_{\Omega_X}\|_{(\mathcal M_X(W_{\pm,\ell}))_*}=0 ,
       \qquad}                                                     \tag{2}
$$
$W_{\pm,\ell}$ 是沿相应空间轴向外移 $\ell$ 的整楔。空集合时略去该切线。

## 型和在极限中

取 $X_i\to X$，$s_i\to s>0$，$\mathcal K_c$ 为 $M_i,\Lambda_i$ 各自谱紧的内部超积，记 $P_c$ 为其投影，极限算子记 $M_*,\Lambda_*$。则在整个内部超积中
$$
    \boxed{\qquad
        [(1+K_{X_i,s_i})^{-1}]
                =(1+K_{*,s})^{-1}P_c,\qquad
        K_{*,s}=\tfrac12(s^{-2}M_*^2+s^2\Lambda_*^2).
            \qquad}                                               \tag{3}
$$
右边先投影再在 $\mathcal K_c$ 上取型和预解。不能只从两枚极限生成元分别下半连续就判定原列的低谱支撑。

具体地，型域中的 $w$ 可取原列代表使两项各自能量收敛到极限值。先用长度连续紧窗及对角选择取长度图等号。再对质量作 $C_{i,R}=\chi(M_i/R)$，$\chi$ 偶 Schwartz，$\chi(0)=1,\ |\chi|\le1$，Fourier 紧支。由质量余弦对真实长度的有限传播（在 07 传播式取 $L=M_i^2$，$U$ 取真实长度的有界光滑截平，按长度截断的链式估计梯度平方有共同上界，再放开截平），
$\|[\Lambda_i,C_{i,R}]\|\le C/R$，如[代表 (2)](gap.md)对 $\sqrt Q$ 的论证。固定 $R$ 后质量图是有界连续乘子传递，长度图至多增加 $C\|w_i\|/R$。在 $\mathcal K_c$ 中长度与质量的有界连续演算均合法，送 $R$ 沿充分慢的对角列趋无穷，上盖和下半连续合用即得两个等号。相同截断先限长度再磨质量说明型域稠密。

对任意有界列 $x_i$，$y_i=(1+K_{X_i,s_i})^{-1}x_i$ 两项能量一致有界，所以 $y=[y_i]\in\mathcal K_c$。它在原列最小化
$$
          \|y_i\|^2+K_{X_i,s_i}[y_i]-2\Re\langle x_i,y_i\rangle .
$$
左端取下极限，用两项下半连续。任一极限型域竞争者按上一段取代表，右端得极限值。故 $y$ 最小化极限泛函，线性项只读 $P_c[x_i]$，得 (3)。

## 低带与共同核

若 $w_i$ 在所述低带，(3) 的连续演算给
$w=[w_i]=\mathbf1_{[0,\lambda]}(K_{*,s})w$。确实一切消失于 $[0,\lambda]$ 的连续紧支函数都消去该波，不需要极限算子在端点无原子。由[核下界 (1)](radial.md)，$P_{\rm int}$ 约化 $K_{*,s}$，补空间下界 $1/4$，故 $P_{\rm int}w=w$。外波沿超滤有强极限，得任意选列
$$
                    [v_i]\in P\mathcal T_n .                       \tag{4}
$$
若 (1) 不成立，取制备费用超过 $i$ 的序列，抽收敛切线子列，(4) 和两楔稿 (1) 给出一列统一有界的制备，矛盾。(2) 由 (1) 取对侧固定截锥后用两楔稿 (2) 的远端比较，或直接以违反列用该稿和远楔包含。

还有一个适用于每份慢纵窗的结论。在 (4) 的任意列上，对任意 $N_i\to_\omega\infty$，在包含两个无穷端的[半侧测量 (1)–(3)](side.md)中
$$
                  P_+[v_i]=P_-[v_i]=0 .
$$
将 $N_i$ 换为任意固定正倍，故整个纵向动量测量只见 $\xi=v_{\rm lab}/N_i=0$。这里可先按 $b$ 取正紧带再读，若无一阶纵矩上盖则不用无界期望。由 t16w [表示余量 (1)][residual] 也有局域纵荷 $b^0=b$。

**范围。** 门槛严格小于 $1/4$。单向量只满足一次 Rayleigh 商小于此值，仍可能含高带部分。没有取到有界菱形的制备，更没有用两边分别制备推出两侧联合单位球的结论。

[wedge]: ../../20261211-conformal-locality/marginal/wedge.md
[order]: ../../20261211-conformal-locality/disk/order.md
[tube]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[cut]: ../../20261211-conformal-locality/marginal/quotient.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
