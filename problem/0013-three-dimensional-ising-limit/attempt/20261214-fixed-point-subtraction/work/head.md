# 实际切线的等宽无限带对偶

以下是候选证明。用[截面律 (1)–(2)](cross.md)的设置、[真实时间片][time]、[片迹局域更新 (1)][update]、[平面去缝][seam]、[有界平面片的交换子局部化 (2)][bounded]。采用同一网的真空循环性，即每枚开菱形上的 Reeh–Schlieder 性质。只在固定实际磁切线上论证。

**结论。** 设 $M$ 是零时面乘法和局部重采样网。对半无限带和双向无限带
$S=\{x>x_*,\ |z|<w\}$，$x_*=0,-\infty$，均有
$$
             M(S^{\rm out})'\subset M(S^\epsilon)
                                \qquad(\epsilon>0).                \tag{1}
$$
因此在至多可数个 $w$ 以外，双向无限带满足
$$
      M(\{|z|<w\})=
                 \big[M(\{z>w\})\vee M(\{z<-w\})\big]'.             \tag{2}
$$
半带可同样将端部和宽度一起外扩，取连续参数的非例外值。证明顺序是先证半带 (1)，再用反射的半带结果证整带 (1)。

## 1　留正长度的中间片

记 $T\in M(S^{\rm out})'$，$\|T\|\le1$。取[截面稿 (1)](cross.md)的 $u,r,v,h,t,c,e_0,\sigma_R,\nu_R$。有等距嵌入
$$
    J:L^2(\sigma_R)\longrightarrow L^2(\pi),\qquad
      (Ja)(\cdot)=\Psi_R a,\qquad
      \Psi_R=\sqrt{d\nu_R/d\pi},
$$
右侧的 $a$ 不读 $r$。按截面稿的变量顺序，嵌入就是在新测度下把 $r$ 纤维放到常数一。$JJ^*$ 是 $r$ 在 $r^d$ 内以 $\lambda_r$ 为参考的更新投影。特别是更换其它底测度只改写 $J$ 的输入坐标，不改投影。

在 $L^2(\sigma_R)$ 中，纤维是
$$
 H_h\otimes K_t=L^2(\pi(du\mid h))\otimes L^2(\pi(dv\mid t)),
 \quad\text{底测度为 }
       \pi(dh)\pi(dt)\lambda_c(dc)\pi(de_0\mid h,t,c).
$$
$J^*T J$ 与底空间全部乘法对易。声称可以写成
$$
                  (J^*T J)_{h,t,c,e_0}=B(h,t,c),                  \tag{3}
$$
并能将它压到前段。令 $1_t$ 为 $K_t$ 中的常数一，在 $H_h$ 上取
$$
  A(h)=\int(1\otimes\langle1_t|)\,B(h,t,c)\,
                       (1\otimes|1_t\rangle)\,\pi(dt)\lambda_c(dc).
$$
$A(h)$ 仍是压缩，作为底空间上的算子记作 $A(h)\otimes1$。置
$$
                  T_R=J(A(h)\otimes1)J^*.                          \tag{4}
$$
则 $\|T_R\|\le1$，对所有只读 $u,h$ 的有界乘法 $a,b$ 有
$$
           \langle a\Psi_R,T_R b\Psi_R\rangle
                     =\langle a\Psi_R,T b\Psi_R\rangle .           \tag{5}
$$
只须将两边在上述底测度下积分。这里 $a,b$ 不读 $r$ 至关重要。下节核实 (3) 及 $T_R$ 的局域性。

## 2　变换后的更新投影

在平面中取 $D\Subset D'$ 两个小开矩形。参考条件律为 $\lambda_D=\pi(dD\mid D'\setminus\bar D)$。若 $D'$ 与 $r^d$ 不交，则 $J$ 交织 $D$ 的原更新与 $L^2(\sigma_R)$ 上使用**同一** $\lambda_D$ 的更新。事实上先以密度平方根换到 $\nu_R$，按[更新 (1)][update]，原投影在给定 $D$ 外的每个纤维上投到 $\sqrt{d\lambda_D/d\pi_D^{\rm cond}}$。换测度使分母变为 $\nu_R$ 的条件律。$\lambda_r$ 不看 $D$，$\lambda_D$ 不看 $r$，故这个投影保持不读 $r$ 的子空间，且其限制是所说的更新。因其自伴，$J^*$ 也交织。乘法的交织只须不读 $r$。

对 $D'\Subset e_0$，上述更新在 $H_h\otimes K_t$ 上为恒等，在 $e_0$ 小片上为严格正向量的秩一投影。因为 $D'\subset S^{\rm out}$，$J^*T J$ 与它对易。故其矩阵元可忽略 $D$。用 $u,v$ 的可数柱函数逐纤维取矩阵元即可，范数有界。可忽略所有 $e_0$ 的证明同[平面补缝][seam]，此处细说条件。底测度与 $\pi$ 的相应边际等价，所以关于依赖哪组记录的断言可回到 $\pi$ 下检验。固定大框内，正距退缩网格块逐片可略，由[条件比较][odds]所给联合条件律与边际积的等价性可同时略去。剩下的有限网格缝、分片边缘的薄带、大框外部，在给定 $h,t,c$ 后，对任何离面正距的固定紧支体柱只多出趋零的条件信息。次序为固定大框消去网格和边带，再送大框趋无穷。由体柱稠密，矩阵元只读 $h,t,c$，即 (3)。

再设 $D'\Subset h$，且 $D'$ 在 $(u\cup r)^{6d}$ 外。这时 $D$ 与 $u,c,r$ 均有正距。给定 $h$ 除 $D$ 以外的部分 $\bar h_D$，各 $H_h$ 可通过条件密度平方根变换统一到
$$
                      H^0=L^2(\pi(du\mid\bar h_D)).
$$
记对应酉为 $L_h$。等价性来自 $D$ 与 $u$ 的正距及[条件比较][odds]。变换后 $u$ 纤维与 $D$ 条件独立，$v$ 纤维不变。于是 $D$ 的更新在固定 $\bar h_D,t,c,e_0$ 时对 $H^0\otimes K_t$ 为恒等，在 $D$ 条件纤维上投到严格正向量。这由同一分母抵消公式得到，$\lambda_D$ 只看 $h$ 内部。因而
$$
       (L_h\otimes1)B(h,t,c)(L_h^*\otimes1)
                \quad\text{可忽略 }D.                               \tag{6}
$$
先得到可依赖 $\bar h_D,t,c,e_0$，再去掉 $e_0$。确实 $\sigma_R$ 底测度下，给定 $\bar h_D,t,c$ 后，$D$ 与 $e_0$ 的联合律与条件边际积等价，因 $D$ 与 $e_0$ 正距，回到 $\pi$ 再用条件比较。故 (6) 的两种可测性同时给出只读 $\bar h_D,t,c$ 的版本。

由 $\lambda_c$ 只读 $r^{3d}$ 内的 $h,t$，对 $t,c$ 的平均权与这份 $D$ 无关，故 $L_h A(h)L_h^*$ 也可忽略 $D$。反过来用同一纤维计算，$A(h)\otimes1$ 与 $D$ 的更新对易。若 $D'$ 在 $t$、$e_0$ 或 $v$ 内，且仍在 $(u\cup r)^{6d}$ 外，则 $u$ 的律只依赖 $h$，$A(h)$ 直接对易于该更新。$c$ 整片在 $r^{2d}$ 内。由交织，$T_R$ 与上列更新及相应内部乘法对易。用[平面去缝][seam]，局部有限的分区线不会减少外部代数，故
$$
                T_R\in M\big(((u\cup r)^{7d})^{\rm out}\big)' .
                                                                    \tag{7}
$$
此处邻域直接跨过内部缝，$(u\cup r)^{7d}$ 是一个开矩形或到左无穷的半带。$S$ 是半带时用[有界片 (2)][bounded]再多留 $d$。$S$ 是双向无限带时用已证的半带 (1)，反射并平移后多留 $d$。两种情况都给 $T_R\in M(S^\epsilon)$。

## 3　把移动的向量换回真空

以下一步免去在整个 $u$ 纤维中展开真空。取 $0<\eta<1$。由[截面稿 (2)](cross.md)，$\Psi_R$ 在 $L^2$ 中可用一份有界局部乘法的平移 $G_R\Omega$ 逼近到上极限误差 $\eta$。对任意固定有界紧支平面乘法 $a$，还有
$$
          \limsup_{R\to\infty}\|a(\Psi_R-G_R\Omega)\|
                         \le\eta\|a\Omega\|.                        \tag{8}
$$
确实再取任意精度 $\delta$ 的局部逼近 $G'_R$。对固定的平移乘法差，$|G'_R-G_R|^2$ 弱算子趋于其真空平均乘单位，故右侧可先取 $(\eta+\delta)\|a\Omega\|+\delta\|a\|$，再送 $\delta\downarrow0$。这里及下文用到的聚类只需有界局部算子平移至无穷远时，任一弱聚点与全部局部算子对易，从而为标量。整面不可约性见[真实磁网的因子证明][dual]。

在截面静止坐标中，选一枚固定的内小菱形及一枚固定的带外小菱形，平移到 $R$ 处后分别属于 $S^\epsilon$ 和 $S^{\rm out}$ 的开发展。用各自真空循环性选有界局部算子 $C,D$，使
$$
           \|C\Omega-G\Omega\|,\quad \|D\Omega-G\Omega\|\le\eta .
$$
以 $C_R,D_R$ 表相应的平移。固定精度后算子范数一致有界。对大 $R$ 它们和 $a$ 对易，故用相同聚类及 (8)，
$$
  \limsup_R\|a\Psi_R-C_R a\Omega\|,\quad
  \limsup_R\|a\Psi_R-D_R a\Omega\|\le 2\eta\|a\Omega\|.
$$
$D_R$ 与 $T$ 对易，而 $C_R^*T_R C_R\in M(S^\epsilon)$。每份固定紧支乘法 $a,b$ 对充分大 $R$ 只读 $u,h$，故将 (5) 左侧用 $C_R$ 替换，右侧用 $D_R$ 替换，得
$$
   \limsup_R
       |\langle a\Omega,(C_R^*T_R C_R-T)b\Omega\rangle|
                       \le C_0\eta\|a\Omega\|\|b\Omega\| .          \tag{9}
$$
这里右侧原配对换成 $\langle a\Omega,T D_R^*D_R b\Omega\rangle$ 后，再用 $D_R^*D_R$ 弱趋于 $\|D\Omega\|^2 1$，且 $|\|D\Omega\|-1|\le2\eta$。$C_0$ 为数值常数。

固定 $\eta$ 取弱算子聚点。整面乘法柱向量稠密，(9) 说明 $T$ 距 $M(S^\epsilon)$ 的算子范数距离至多 $C_0\eta$。令 $\eta\downarrow0$ 证 (1)。没有要求循环近似的算子范数在 $\eta\downarrow0$ 时有上盖。最后用可分空间上递增代数单位球的右跳点至多可数，证 (2)。

**范围**　这里的正裕量 $\epsilon$ 可任取小，不能把中间真空隙直接改成长度零。对偶的精确等式先只在非例外参数使用。在曲管中改动共同背景还要另接[扩张对偶](transport.md)，本篇只处理同一普通空间平面。

[time]: ../../20261213-single-source-dynamics/work/timeslice.md
[update]: ../../20261211-tangent-uniqueness/fk/projection.md
[odds]: ../../20261211-tangent-uniqueness/fk/subplane.md
[seam]: ../../20261211-ising-c4-02-entropy/seam/slice.md
[bounded]: ../../20261211-ising-c4-07-radial-comparison/cone/limit.md
[dual]: ../../20261213-single-source-dynamics/work/dualdisk.md
