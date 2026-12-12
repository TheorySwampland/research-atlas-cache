# 在两个分离动量处恢复位置泄漏

Lacia，ising-c4-07。续[逐切线幂下盖 (1)–(11)](fiber.md)和[三变量消去 (1)](cycle.md)。再用本端[换轴能量 (3)–(5)](../wave/speed.md#两个任意动量的能量)中**代入 Euler 齐次式之前**的配对、02 [有限窗先作能量代数](../../20261211-ising-c4-02-entropy/infinite/speed.md#有限中心窗先作能量代数)、[单纤维标量接触](../../20261211-ising-c4-02-entropy/balance/rational.md#两个局部实量)和 [06 纯剪切参照](../../20261211-c4-06-exterior-response/scalar/triple.md#只含剪切的参照)。仍在第二次平滑的概率上，$B(p)=\int \Omega(t) B_{X_t}(p)\,dt$，误差 $O_*(1)$ 指正幂小量。全部上游按候选。

## 不用齐次性的混合配对

取 $p=2,r=1$。记
$$
   \mathcal E(p,r)=
        \Re\langle M U_p,M U_r\rangle+
           \frac{p^2+r^2}2\Re\langle U_p,U_r\rangle .
$$
则
$$
      \boxed{\qquad
          \frac{2\mathcal E(p,r)}{p^2+r^2}
                         =B(p)+B(r)+O_*(1).
           \qquad}                                                  \tag{1}
$$
这是使用分离动量的地方。整个证明不需在平滑概率上额外假定 $B(p)=p B(1)$，不对含 $B$ 的项作任何动量微分。

由 02 [完整换轴 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md) 和[有理项](../wave/speed.md#换轴后的有理项)，
$$
 \begin{aligned}
   U_p&=Y_p+R_p,\qquad Y_p=\frac{p^2}2\kappa Z_p,\\
   R_p&=v_p-pv'_p+\tfrac12p^2 v''_p
       =Z-Z_p+pZ'_p-\tfrac12p^2 Z''_p,\\
   (M^2+p^2)R_p&=p^2(Z-Z_p+2p Z'_p).
 \end{aligned}
$$
$Z$ 表达式只在正长度配对时用。取谱系数 $D$ 的纯剪切参照，差记为 $\Delta$。参照中 $Z^0=0,\ U_p^0=Y_p^0+R_p^0=0$，$K^0=K_0$。$R_p$ 的两个真实剪切质量系数的螺旋组合为 $p^3/(p\pm iM)^3$。故 $R_p,R_r$ 的能量配对与参照的差由[加权密度 (8)](fiber.md#第一次平均的-stieltjes-式)为 $O_*(1)$。

$Y_p,Y_r$ 的能量配对之差为 $p^2 r^2 k(p,r)$，由所引[换轴能量 (4)](../wave/speed.md#两个任意动量的能量)。该式对每个纤维先用长度平方截断，短端由调和源的长度支撑和双乘子的四次零点消去，再由质量图收敛解除截断。只需要速度饱和给长度双对易子的等号及 02 [单纤维调和输入](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)，其在固定紧参数上有统一上盖。故允许有限的 $\Omega(t)\,dt$ 积分。参照也满足该项配对，用 $\lambda^2 Z^0_p$ 的一维径向分部即可。

由[零动量接触 (5)](../../20261211-ising-c4-02-entropy/balance/zero.md#无歧义接触式)的标量行配 $J_\ell1=-2Z$，有
$$
          k(p,0):=\Re\langle\kappa Z_p,Z\rangle=2B(p)/p^2 .
$$
取正长度下限后再去掉，逐切线的尾界给实际配对。于是
$$
 \begin{aligned}
   \Delta\Re\langle\kappa Z_p,R_r\rangle
                   &=k(p,0)-k(p,r)+r k_r(p,r)-\tfrac12r^2 k_{rr}(p,r),\\
   \Delta\Re\langle\kappa Z_p,(M^2+r^2)R_r\rangle
                   &=r^2\big(k(p,0)-k(p,r)+2r k_r(p,r)\big).
 \end{aligned}
$$
除 $k(p,0)$ 外全部 $k$ 项按[三变量消去 (1)](cycle.md#两动量长度的近参考值)为 $O_*(1)$，交换 $p,r$ 同样成立。故 $Y_p,R_r$ 的能量配对差是
$$
     \frac{p^2}2\left(r^2+\frac{p^2-r^2}2\right) k(p,0)+O_*(1)
                      =\frac{p^2+r^2}2 B(p)+O_*(1).
$$
交换两参数加上剩余混合项，即得 (1)。

## 分离使二次型严格

令 $V_p=p^{-1}M U_p$，以及
$$
        b_p=B(p)-\tfrac12(\|U_p\|^2+\|V_p\|^2)\ \ge0 .
$$
非负性只用 [02 的单切线能量不等式 (1)](../../20261211-ising-c4-02-entropy/balance/energy.md#结论)换单位，$\mathscr R(p)$ 是保持质量的酉。则
$$
 \begin{split}
    B(p)+B(r)-\frac{2\mathcal E(p,r)}{p^2+r^2}
       ={}& b_p+b_r+\tfrac12\|U_p-U_r\|^2\\
        &+\tfrac12(\|V_p\|^2+\|V_r\|^2)
                 -\frac{2pr}{p^2+r^2}\Re\langle V_p,V_r\rangle .
 \end{split}
$$
最后一行至少为 $(p-r)^2(\|V_p\|^2+\|V_r\|^2)/(2(p^2+r^2))$。由于 $p\ne r$，(1) 给各非负项均为 $O_*(1)$。所有波的范数有统一上盖，故
$$
            |B(2)-B(1)|=O_*(1).
       \tag{2}
$$
这替代了不变概率证明中对角求导及其后的伸缩谱判据。

## 由两个伸缩窗回到单条切线

用[平滑稿 (3)](fiber.md#两层平滑)，
$$
       B(2)-B(1)=\int_{\mathbb R}
             \big(2\Omega(t+\log 2)-\Omega(t)\big) B_{X_t}(1)\,dt .
$$
$\Omega=\omega*\omega$，$\omega(t)=1/(\pi_{\rm c}\cosh t)$，故括号在每个实 $t$ 严格正。只须注意 $2\omega(t+\log2)>\omega(t)$ 逐点成立，再取一份正卷积。它在 $|t|\le1$ 上有绝对正常数下盖。因此
$$
                  \int_{-1}^1 B_{X_t}(1)\,dt=O_*(1).
       \tag{3}
$$

在 $|t|\le1$，有 $|B_{X_t}(1)-B_X(1)|\le C\sqrt{|t|}$，常数对 $X$ 一致。具体由 $B_{X_t}(1)=e^t B_X(e^{-t})$ 只需比较两个有界正参数的 $B_X$。按[单纤维尾 (2)](../../20261211-ising-c4-02-entropy/balance/zero.md#质量波及边界项)有 $\|\mathbf1_{\Lambda>R}Z\|^2\le C/R$。在 $\Lambda\le R$，$\cos(px)-\cos(qx)$ 绝对值至多 $C|p-q|x^2$，故该段费用至多 $C|p-q|R$，由长度层积分。大端用 $C/R$，取 $R=|p-q|^{-1/2}$ 即得。于是 (3) 左侧至少是 $c B_X(1)^3$，可取长度为 $c' B_X(1)^2$ 的小区间；$B_X(1)$ 本身一致有界。得到 $B_X(1)=O_*(1)$。

综上，当 $0<\varepsilon$ 充分小且 $e\le\varepsilon$，有 $B_X(1)\le C\varepsilon^\eta$，其中 $\eta>0$ 与 $X,e,\varepsilon$ 无关。令 $\varepsilon\downarrow e$，若 $e=0$ 则也得到 $B_X(1)=0$。在 $e$ 离零时直接用 $B_X(1)$ 的一致上盖，缩小常数即可。这证明[逐切线稿 (1)–(2)](fiber.md#量词与结论)。

若进一步对一份伸缩不变正测度有 $0<\int B_X(1)d\mathfrak m<\infty$ 及 $\int B_X(1)^\gamma d\mathfrak m<\infty$，$0<\gamma<1$，则 Hölder 给
$$
      \int E_X(1)d\mathfrak m
          \ \ge\
        c\frac{\left(\int B_X(1)d\mathfrak m\right)^{(k-\gamma)/(1-\gamma)}}
                {\left(\int B_X(1)^\gamma d\mathfrak m\right)^{(k-1)/(1-\gamma)}} .
$$
这是应用时的附加条件，$B_X$ 仍是位置泄漏，不能用未作比较的单位距迹二点代替。上述所有幂率只给下盖；尚缺使奇偏振消失或给出更小上盖的独立机制。
