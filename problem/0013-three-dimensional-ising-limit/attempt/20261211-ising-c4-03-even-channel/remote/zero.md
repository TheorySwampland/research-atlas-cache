# 余量共同核的外腿没有原单位的动量

ising-max-03，Lacia。取[整圈 (1)](annulus.md)、[分腿交织 (1)–(2)](column.md)的实际切线列及全部候选前提。另用 t16w [表示余量 (1)–(2)][residual]、07 [普通角平均应力 (2)][angle]及[两端图逼近][aff]。$a,b,k$ 均表**原单位**的平移动量，$E=(a+b)/\sqrt2$。$\mathcal E=\mathcal T\cap\ker A\cap\ker D$。使用 $R_i\to_\omega\infty$ 的推进坐标 $(u,v/R_i^2,y/R_i)$ 作分腿，但在原单位解释两个因子。

## 结论

对任意单位 $z=[z_i]\in\mathcal E$，按整圈稿选慢变空环 $l_i\to_\omega0,\ L_i\to_\omega\infty$，用分腿稿的 $\zeta_i$ 和 $\sigma_i$。则对每个 $\delta>0$，
$$
      \boxed{\qquad
        \lim_\omega\operatorname{Tr}\big(\sigma_i\mathbf1_{E_i>\delta}\big)
                                      =0 .
          \qquad}                                                   \tag{1}
$$
并且在两份空间的能量紧超积中，原单位总平移作用在 $\zeta$ 上等于第一份单独平移。对任意原单位的局域列，只要一致有界、支撑在共同有界菱形中，记为 $X_i$，则
$$
 \boxed{\qquad
       \lim_\omega\left(\langle z_i,X_i z_i\rangle
              -\langle\zeta_i,(X_i\otimes1)\zeta_i\rangle\right)=0 .
         \qquad}                                                    \tag{2}
$$
此式允许原列 $X_i$ 不保能量紧性。外腿零能并不表示其在原真空上，结论仅限物理平移。

## 带与局域作用

取[分腿稿](column.md)中的 $s_i\to_\omega\infty$，$s_i\ll L_i$。宏观中心 $s_i$ 菱形最终包含任意固定原菱形，故 (1) 的列交织给 (2)，用 $\|(1-C_i^* C_i) z_i\|\to_\omega0$。同样对任何趋零的原物理平移，宏观几何参数趋零，故分腿稿 (2) 给 $\zeta_i$ 对两因子总平移有原列一致小参数连续模。这给 $E_i\otimes1+1\otimes E_i$ 的上端谱紧性，特别每腿分别紧。固定原平移下的 (2) 式交织又给总动量联合谱在 $\zeta$ 上和原 $z$ 相同，先取群矩阵元即可。

证明 (1) 时可先要求 $z$ 在固定原能带上。事实上 $\mathcal E$ 约化物理平移，因在 $\mathcal E$ 上 $a=a_0$，$a_0,b,k$ 从属于 $\mathfrak B$。对可数个能带截断及原波可以在整圈稿选共同空环，也可对原有空环另取较窄的空环使这些截断都适用。为保留原有 $\sigma_i$，后一种情形采用相同的 $F_i$，它只读的内外记录没有改变，故对应的两边际和张量波不变。按普通范数逼近，分腿收缩不放大误差，故可撤去截断。以下固定能带后，$\zeta$ 由上一段在同一总能带上，可给两列分别取稍宽带的代表作矩阵元检验。

## 只在第一腿读取应力

取未来零轴 $m=m(\theta)$，时间分量定为 $1/\sqrt2$，选非负光滑角密度 $h$ 支在远离 $n$ 的小开段且在其内一段严格正。记 $P_m$ 为相应光向平移动量，$g$ 为光滑紧支横窗，$0\le g\le1$。在固定有界能量槽间可令
$$
                      T_i=\int h(\theta)H_{i,m(\theta),g}\,d\theta .
$$
则
$$
        \lim_\omega\langle z_i,T_i z_i\rangle
              = \lim_\omega\langle\zeta_i,(T_i\otimes1)\zeta_i\rangle .
                                                                    \tag{3}
$$
两边采用共同有界带的代表。先令 $\widehat g$ 光滑紧支离零，在法向取 Fourier 窗于共同能带内的所有转移上恒一。07 普通角平均应力式将 $T_i$ 在带间换成一枚固定时空 Schwartz 应力。由 07 两端图逼近，在固定带上可以任意精度换为共同有界菱形的有界元，误差按算子范数，故放大到第一腿张恒等仍适用。再用 (2)。用 Fourier 一次范数逼近撤掉 $\widehat g$ 的截断，因 $H_{m,g}$ 在共同带上的上盖只依赖 $\|g\|_\infty$ 和能带。此时原 $g$ 的正性可以使用。没有在张量波上假设第一腿单独的原列 Lorentz 连续模。

$z$ 在 $\ker A$ 上。由 t16w 表示余量稿 (2)，对任一上述方向，取固定横截窗 $g_R(y)=\gamma(y/R)$，先作超滤再送 $R\to\infty$，在 $z$ 上的读数增至 $P_m$。在固定 $R$ 下可以先将角积分移入极限，因 $z$ 有原轴零旋转的共同连续模，沿角段由该零旋转搬运，见 07 [异轴 (3) 后][axis]。也可用该角平均的公共应力表达和分片 Riemann 逼近，后者在原轴连续模下于固定能带一致。故 (3) 的左边趋于
$$
                  \left\langle z,\int h(\theta)P_m\,d\theta\ z\right\rangle .
$$
右边在每个 $R$ 都不超过相应的**第一腿**动量期望，因为 $0\le H_{i,m,g_R}\le P_{i,m}$。而总动量期望与原波相同。故第二腿的 $\int h P_m$ 期望必为零。该角平均是严格类时能量，至少为原 $E$ 的某个固定正倍。由此得第二腿的零能支撑，按前述截断逼近即证 (1)。

## 缺口

若再得第二腿在同一单位的真 $Q_i$ 谱尾紧，08 [零能排除 (2)][tight]的统一双谱窗估计给
$\operatorname{Tr}((1-p_{\Omega_i})\sigma_i)\to_\omega0$。确实先限 $Q_i\le L$，再用外横轴的低能投影上盖 $C(\delta L)^{1/4}$，最后撤两端。从而原 $z_i$ 只读内圈的误差趋零。但当前没有从原波的 $Q_i$ 谱紧性导出这一份紧性。[分腿交织 (2)](column.md)是几何包含下的酉交织，不可直接应用于 $e^{itQ_i}$。

[residual]: ../../20261211-conformal-locality/marginal/residual.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[aff]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[axis]: ../../20261211-ising-c4-07-radial-comparison/lattice/axis.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
