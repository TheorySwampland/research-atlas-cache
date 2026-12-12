# 任意有号实源的零磁荷压住远端热响应

使用[多盒稿](addition.md)的条件和规范。另用 [Ding–Song–Sun，推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)（已核原文命题）。对铁磁有限图上任意有号实外场 $h$，
$$
                     \operatorname{Cov}_h(\sigma_i,\sigma_j)\le G(i,j).
 \tag{1}
$$
右边为同图零场。对无限格、有限支撑 $h$ 随自由边界耗尽即得。以下不对一般局部非负密度假定 (1)。

## 磁荷给出的单侧幂

令 $F$ 是支在 $Q_s$ 的指数权 $\exp(\sum h_x\sigma_x)$ 除以其均值，允许部分坐标钉成预定符号。令 $a=g_s\ell(F), b=p_sL(F)$。有模型常数 $\theta,C>0$ 满足
$$
                        b\le C |a|^\theta.                         \tag{2}
$$
特别地，中性场 $a=0$ 的热响应只能非正。对任意实际磁切线 $X$ 和实光滑紧支源 $h$ 有
$$
                   Q_X(h)=0\ \Longrightarrow\ B_X(h)\le0 .
                                                                   \tag{3}
$$
结论在任意固定支撑盒内有一致的 (2) 型界。

取 $R=ks$，$k$ 充分大，$y=R e_1$，$z=y+\lfloor R/40\rfloor e_2$。由[热秩一][rank]和[两端乘积][product]，
$$
   E[(F-1)\sigma_y\sigma_z]
          = b\,p_s^{-1} \operatorname{Cov}_0(\sigma_0\sigma_{e_1},
                                                    \sigma_y\sigma_z)
             +O(g_R^2 P k^{-\zeta}),\qquad
   \operatorname{Cov}_0(\sigma_0\sigma_{e_1},\sigma_y\sigma_z)
                    \asymp p_R g_R^2 .                             \tag{4}
$$
这里 $P=p_R/p_s$。第一式先把远端两站分别条件到自身半宽 $\lfloor R/200\rfloor$ 的面，代价各为 $C g_R$。远端点与近端点的尺度比在第二式中均符合两端乘积的间隔要求。按[奇通道误差 (3)](addition.md)，对 $w=y,z$ 有
$$
     |E[F\sigma_w]| \le C g_R \left[|a|d+(P/d)k^{-\zeta}\right].
$$
对照 $a$ 的单位，主项是 $(a/g_s)G(w)$。把 (1) 写成 $E[(F-1)\sigma_y\sigma_z]\le E[F\sigma_y]E[F\sigma_z]$。结合 (4)，若 $b>0$，则
$$
 b\le C\left[k^{-\zeta}+|a|^2 d^2/P+
                                    (P/d^2) k^{-2\zeta}\right]
       \le C'\left[k^{-\zeta}+|a|^2 k^{1-\zeta}\right].
$$
$a=0$ 时送 $k\to\infty$，否则取 $k\asymp\max(k_0,|a|^{-2})$ 得 (2)，可用 $\theta=2\zeta$。固定支撑的钉值取有限源极限即可。对切线先用 (2)，再按[磁][mag]、[热][heat]两条泛函传递换单位得 (3)。没有把趋零的磁荷预先当作每枚格上恒零。

另一个有用的极限用固定 $s$，令 $k\to\infty$。若 $a=0$，则 $E[F\sigma_y]E[F\sigma_z]=o(g_R^2P)$，故
$$
 \lim_{R\to\infty}
 \frac{\operatorname{Cov}_F(\sigma_y,\sigma_z)-G(y-z)}
      {\operatorname{Cov}_0(\sigma_0\sigma_{e_1},\sigma_y\sigma_z)}
                         = L(F).
$$
这给出中性源的热响应作为普通连通二点损失的有号系数。

## 一枚短键和无穷远处的条件负定性

在格上，任意有限实权 $c$ 若 $\sum c_i=0$，则
$$
                  \sum_{ij}c_i c_j L(\sigma_i\sigma_j)\le0.        \tag{5}
$$
直接沿 $F_t=\exp(t\sum c_i\sigma_i)/E\exp(t\sum c_i\sigma_i)$ 对 (1) 在 $t=0$ 求二阶导。记 $V=\sum c_i\sigma_i$，得到
$$
            \operatorname{Cov}(V^2,\sigma_y\sigma_z)
                        \le 2 E[V\sigma_y] E[V\sigma_z].
$$
因为 $\ell(V)=0$，右端除以 (4) 的键协方差趋零。左端的相同比值趋 $L(V^2)$。此处如果只在 (2) 对 $t$ 展开，可能会损失阶数。

任意切线上 $A_X(0)=0$，$A_X(y)=\Lambda_X(X(0)X(y))$（$y\ne0$），故 (5) 也给
$$
                      \sum c_i c_j A_X(x_i-x_j)\le0 .
$$
对角直接用 $\sigma_i^2=1$，其余由[逐点传递][slope]。另一方面，有限位置 $w$ 的归一化能量插入 $\varepsilon(w)$ 按[短键稿][insert]理解。对支撑避开 $w$ 的实光滑紧支 $h$，
$$
 E[X(w)X(h)]=0\quad\Longrightarrow\quad
                  E[\varepsilon(w)X(h)^2]\le0.                     \tag{6}
$$
确实在格上用 $V=X_s(h)-\delta_s X_s(f)$ 令 $E[V\sigma_i]=0$，其中 $i=\lfloor sw\rfloor$，$f$ 固定非负非零且支撑避开 $w$。分离点收敛给 $\delta_s\to0$。将上一二阶导数式的 $y,z$ 换成 $i,i+e_1$，右端精确为零。乘以热单位传到切线即得 (6)，无需格点收敛的速度。对一般实 $h$ 包含 $w$ 时，也可先用分离的 $h$ 截断，并在具备相应插入一致可积性时放宽。

## 对称源的一个后果

若 $h$ 在关于过原点的某个平面反射下变号，则 $Q_X(h)=0$，由磁泛函反射不变和奇性。更一般地，只要存在刚体运动把 $h$ 变成 $-h$ 即可。因而对任意非负 $t$ 都有 $B_X(th)\le0$。这一整条实源曲线的不等式不依赖尺度协变。恰在两个源远隔且互为负平移、单枚磁荷非零时，[多盒式 (4)](addition.md) 的负交叉项使此不等式严格。

[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[product]: ../../20261211-tangent-uniqueness/thermal/product.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[insert]: ../../20261211-tangent-uniqueness/thermal/insertion.md
[slope]: ../../20261211-tangent-uniqueness/defect/thermal-slope.md
