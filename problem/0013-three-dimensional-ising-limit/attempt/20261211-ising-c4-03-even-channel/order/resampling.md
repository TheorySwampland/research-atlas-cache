# 单面限制为零时的局部重采样

ising-c4-03，Lacia。版本 1，2026-12-11。固定同一实际磁切线。采用[有限面片 (1)–(8)](../plane/slit.md)、[交线稿的单孔下盖](../trace/line.md)、t13s 的[片迹条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)、[开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)与[局部重采样](../../20261211-tangent-uniqueness/fk/projection.md)。以下是条件推导。

## 一项标量决定的响应

令 $H$ 为关于一张真面 $P$ 的反射 $\theta$ 不变、满足大球三次界的相容外响应。额外假设

$$
       H(J)=0\quad\text{对全部只读 }P\text{ 的有界局部读数 }J .
 \tag{1}
$$

则[有限面片 (2)](../plane/slit.md)中的 $\lambda_H(D)$ 在面片半宽 $L\to\infty$ 时有**共同极限** $\lambda_H$。对下面的单侧局部换元 $Y$ 和任何有界局部面权 $J$，

$$
 \boxed{\qquad
 H(JY)=-\tfrac12\lambda_H\,\mathfrak B(J),\qquad
 \mathfrak B(J)\ge0\quad(J\ge0),\qquad
 \mathfrak B(1)>0 .
 \qquad} \tag{2}
$$

其中 $H$ 和 $\mathfrak B$ 均先积分私有随机数。$\mathfrak B$ 只依赖实际场律与所选的重采样。这个结论已用 (1)，不声称 (1) 对所有三次响应成立。也还未证明共同极限为零。

## 单侧局部权

以下面片均为以原点为中心的方片。取 $U\Subset V\subset P$，半宽例如一与八，记面记录为 $(a,e,c)$，依次在 $U,V\setminus U,P\setminus V$。用 $\nu_e(da)$ 表只给定 $e$ 后的 $a$ 条件律，令

$$
     r(a,e,c)=\frac{d\pi(da\mid e,c)}{d\nu_e(da)}.
$$

取同心立方开壳 $2<|x|_\infty<4$，其正侧全部资料记为 $Z$，负侧经镜像搬回后为 $Z'$。令 $\mu_{e,c}$ 是给定 $(e,c)$ 的 $Z$ 条件律，

$$
 q(z;a,e,c)=\frac{d\mathbb P(Z\in dz\mid a,e,c)}{d\mu_{e,c}(dz)} .
$$

由片迹条件比较，$r,q$ 和它们的倒数皆有确定上盖。$Z$ 与 $U$ 相隔正距，给定的面记录可沿有限矩形穷尽，目标开壳可从离面正距的部分穷尽。给定整面时，$Z,Z'$ 独立同律。

另用独立均匀数 $\omega$ 从 $\nu_e$ 取一枚 $b$。可以采用标准 Borel 坐标及可测的条件抽样函数。令

$$
      Y=\sqrt{\frac{r(b,e,c)}{r(a,e,c)}}\
                  \frac{q(Z;b,e,c)}{q(Z;a,e,c)} .
 \tag{3}
$$

$Y$ 有正的确定上下界，且有只读 $a,b,e,Z$ 的版本。说明后一个局部性。按两侧条件独立，$Y\theta Y$ 是给定 $e,c,Z,Z'$ 后，$a$ 相对于 $\nu_e$ 的后验密度在 $b$ 与 $a$ 两处的比。开壳含有分隔 $U$ 和 $P\setminus V$ 的整圈。给定 $Z,Z'$ 已确定整壳，因为删掉零体积中面不改体场。开壳内外条件独立，再将 $e$ 中属于内壁以内与外壁以外的记录分别给出，仍条件独立。边线无额外资料。故上述后验可只读 $e,Z,Z'$，且给出更远的体场也不改变后验。

对给定 $e$，可以将 $(a,b,Z,Z')$ 的测度类固定为 $\nu_e\otimes\nu_e\otimes\mu_e\otimes\mu_e$，其中 $\mu_e$ 是只给 $e$ 后的 $Z$ 条件律。确实 $Z$ 与 $c$ 亦相隔正距，故 $\mu_{e,c}$ 与 $\mu_e$ 由条件相对密度双向可比。再用 $r,q$ 即可。对同一 $e,a,b$ 和两次 $c$ 的抽样，(3) 中的正函数分别乘上其在 $Z'$ 的拷贝，乘积在 $\mu_e\otimes\mu_e$ 下几乎处处相等。两函数的商为正常数且平方为一，故两函数相等。按 $c$ 平均即给所需版本。$\theta$ 在这里保留同一个 $\omega$，将 $Z$ 换成 $Z'$。

作为检验，整面预测和正侧远读数 $A$ 的条件协方差满足

$$
  u_Y=E[Y\mid a,e,c,\omega]
        =\sqrt{r(b,e,c)/r(a,e,c)},\qquad
  \Gamma_P(Y,A)=u_Y\big(u_A(b,e,c)-u_A(a,e,c)\big).
 \tag{4}
$$

后一式令 $A$ 的支撑在壳以外并与壳分离。给定 $Z,e,c$ 后，$A$ 的上半空间预测不依赖 $a$。可由整面分隔和上述整壳分隔先给出 $Z'$ 再积掉，或在上半空间内直接用开壳。这时 (3) 恰交换 $Z$ 的两份条件律，得 (4)。

## 两侧同时改变时

设 $J$ 可以读 $a,b,e$ 及任意固定的额外局部面记录，写成 $J(a,b,e,c)$，其中对 $c$ 只读固定有限半径。在 $H$ 的定义域中对 $\omega$ 先积分。由 (1) 有

$$
                 H(J)=H(JY\theta Y)=0.                              \tag{5}
$$

第二式在包含所有被读区域的大球外取有界密度 $h$ 实现 $H$，给定开壳和除 $a,b$ 外的记录。此处“除 $a,b$ 外”只指已有的面资料及远于开壳的 $h$，不额外给出小球内的非面记录。上节的后验比将 $a,b$ 的条件联合律交换，故 $E[h JY\theta Y]=E[h J(b,a,e,c)]$。右侧先积 $b$ 后是局部面权的 $H$ 配对。$J$ 若还读独立均匀数，可先给定 $e,b$ 对它作条件平均。这个换元不要求 $H$ 给出正密度。

## 只改一侧时

对半宽 $L$ 的面片 $D$，令 $v_D=\Pi_D Y$，固定私有随机数计算。由 (3) 的正上下界与[有限面片稿 (6) 前](../plane/slit.md)的近远分离及[点标记 (6)](../mark.md)，

$$
 c\le v_D,u_Y\le C,\qquad
                \|v_D-u_Y\|_\infty\le C L^{-1-\kappa}.
 \tag{6}
$$

这里与下面的式子在 $\omega$ 上几乎处处成立，并有共同上盖。定义

$$
       \mathfrak B(J)=\int_0^1
                \mathcal B\big((J/u_Y)Y,Y\big)\,d\omega .
 \tag{7}
$$

先把 $u_Y$ 换成一枚固定大面片的预测，再取上确界范数极限。该延拓合法，因为由面片稿的整面协方差乘积定义，局部真面权 $K$ 满足

$$
   \mathcal B(KY,Y)
    =\lim_{t\to\infty}\frac{E[K\,\Gamma_P(Y,A_t)^2]}
                             {E[\Gamma_P(A_1,A_t)^2]},
     \qquad |\mathcal B(KY,Y)|\le\|K\|_\infty\mathcal B(Y,Y).
$$

参考窗 $A_t$ 沿用面片稿，$Y$ 支撑固定、逐个 $\omega$ 上界统一。故 $\mathfrak B$ 在非负权上非负。

对 $J_D(Y,Y)=(Y-v_D)(\theta Y-v_D)$，按 (5) 有精确等式

$$
        H[(J/v_D)J_D(Y,Y)]=-2H(JY).                                 \tag{8}
$$

因为第一项的两侧改变可用 (5)，末项只读面，两个交叉项的 $v_D$ 抵消。为将 $J/v_D$ 换成 $J/u_Y$ 对应的权，不应直接乘上 $H$ 在大球的范数。使用如下上盖，对 $K$ 只读 $D$ 及私有数时

$$
       |H[K J_D(Y,Y)]|\le C C_H\|K\|_\infty .
$$

确实，在半径 $8L$ 外读 $H$ 的有界代表，代价至多 $C_H O(L^3)$。给定整面和上下远端侧顶壁，$K$ 已定，两个中心化预测按面片稿 (6) 各付 $C b_P(r,cL)$，$r$ 固定。两侧独立，平均后的平方上盖是 $O(L^{-3})$。故先用一枚半宽 $t\ll L$ 的 $v_t$ 替代 $v_D$，费用 $O(t^{-1-\kappa})$。固定 $t$ 后使用[有限面片 (2)](../plane/slit.md)于第一端 $(J/v_t)Y$、第二端 $Y$，再送 $t$ 趋无穷，得到

$$
             -2H(JY)=\lambda_H(D)\mathfrak B(J)+o(1).             \tag{9}
$$

## 严格正性与极限

由 (4) 和双向密度界，有

$$
 \begin{aligned}
 \int_0^1 E[\Gamma_P(Y,A_t)^2]\,d\omega
     &\asymp E_\pi\operatorname{Var}\big(u_{A_t}\mid e,c\big)
       \asymp t^{-3}.
 \end{aligned}
$$

首个比较给定 $(e,c)$，$a,b$ 分别按 $r\nu_e$ 与 $\nu_e$ 独立抽样，$u_Y$ 上下有界。第二个比较是固定孔 $U$ 对高度 $t$ 磁读数的补表误差，换到 $t$ 单位后用[交线稿单孔下盖与 (4)](../trace/line.md)。亦可用该稿末段的清洁 Harnack 与条件 Cauchy 原证，常数在实际切线的换单位族上一致。分母由面片稿 (8) 同阶，(6) 给 $1/u_Y$ 的正下界，故 $\mathfrak B(1)>0$。在 (9) 取 $J=1$，迫使 $\lambda_H(D)$ 有共同极限。代回证明 (2)。

以上输入采用本机 t13s `53550e6` 的片迹、开壳与重采样页，以及同端面片、点标记、交线页面于 2026-12-11 21:18 的版本。式 (2) 只处理满足 (1) 的响应和这里的局部换元族。尚未证明没有这样的非零 $H$，也没有证明所有响应都满足 (1)。
