# 镜面虚场的外点差与零场差

ising-01，Lacia。候选。使用 09 端[正虚窗无零域 (1)–(3)、(7)][tube]、[删图展开 (2)–(3)][delete]及 05 端[复鞅差 (2) 的扇形论证][sector]。与本端[一次条件化的正余项 (1)](../walk/reflux.md)同一扇形，这里保留镜差与零场差的定量关系。固定三维临界无限自由格的部分再用 05 端[清环屏障 (1)][barrier]。这里的镜面是**真分隔集**，也可由在自镜边上插点得到。仅有图的镜像对称不够。未去掉下文的相位条件。

## 有限图

取有限零场铁磁图，镜像对合 $\theta$ 的不动点集为 $S$。图的其余部分分为两片 $L,\theta L$，二者无直接接键。非负虚角 $v$ 支在 $L\cup S$，假定 $M(v)=E\cos\sigma(v)$ 在径向首根前。设
$$
       q_j(v)=\frac{E[\sigma_j\sin\sigma(v)]}{M(v)},\qquad
       G(j,v)=E[\sigma_j\sigma(v)] .
$$
以 $\Phi_S(v)=\arg E[e^{\mathrm i\sigma(v)}\mid\sigma_S=+]$ 记沿剂量从零提升的相位。若
$$
            \Phi_S(v)\le B<\pi/10 ,
$$
则对每枚 $z\in L$ 有
$$
 \boxed{\qquad
     q_z(v)-q_{\theta z}(v)
        \ \ge\ \cos(5B)e^{-4B\tan(4B)}
                     [G(z,v)-G(\theta z,v)]\ \ge0 .
 \qquad}                                                         \tag{1}
$$
特别地，$z$ 与 $v|_L$ 在 $L$ 内有正键路时，第一处差严格正。$B$ 可以固定，不要求窗总质量小。

给定 $S$ 上的图样 $\eta$ 后，两片独立且镜像同律。在 $L$ 上，$\eta$ 诱导实场 $h$，全正图样诱导 $b$，故 $|h|\le b$。把 $v|_L$ 写成 $u$，$v|_S$ 写成 $w$。令 $Z$ 为片 $L$ 自由零场下的 Laplace 配分，$m_j,\Gamma_{jk}$ 是其对数一阶、二阶导数。置
$$
   A_\eta=\frac{E[e^{\mathrm i\sigma(v)}\mid\eta]}{M(v)}
       =\frac{e^{\mathrm i w\cdot\eta} Z(h+\mathrm i u)}{Z(h)M(v)}.
$$
由整图[无零域 (1)][tube]把镜面按图样钉死，得 $|A_\eta|\ge1$。相位对实场单调及翻号给 $|\arg A_\eta|\le B$。条件独立性和有限图积分给精确公式
$$
 \begin{aligned}
 q_z(v)-q_{\theta z}(v)
   &= E_\eta\Im\left[A_\eta(m_z(h+\mathrm i u)-m_z(h))\right]\\
   &=\sum_{j\in L}u_j\int_0^1
                  E_\eta\Re[A_\eta\Gamma_{zj}(h+\mathrm i t u)]\,dt .
 \end{aligned}                                                     \tag{2}
$$
同一条件化下 $G(z,v)-G(\theta z,v)=\sum_{j\in L} u_j E_\eta\Gamma_{zj}(h)$，由 FKG 非负。

下面核对 (2) 中的相对常数。因 $\arg Z(b+\mathrm i u)\le B$，按[正虚角 (7)][tube]给 $b$ 加一枚自由鬼站，删图时相位不增。故对每一自由删图 $D\subseteq L$、$|k|\le b$、$0\le s\le1$，
$$
                |\arg Z_D(k+\mathrm i s u)|\le B .
$$
此处各站场取限制，先按非负实场时的剂量单调，再用有号实场时的实坐标单调。由[双流 (2)][delete]，任一 $D$ 上的 $\Gamma_{ij}^D(k+\mathrm i s u)$ 为零场非负权乘删图配分比平方之和，每项辐角在 $[-4B,4B]$。对
$$
       L_D(k)=\log\frac{Z_D(k+\mathrm i t u)}
                              {Z_D(k) Z_D(\mathrm i t u)}
$$
沿虚剂量积分得 $|\partial_{k_i}\Re L_D|\le\tan(4B)\partial_{k_i}\Im L_D$。由 $\Re L_D(0)=0$ 和盒内相位振幅至多 $2B$，得 $0\le\Re L_D(h)\le 2B\tan(4B)$，下界用无零域。又有 $Z_D(\mathrm i t u)\ge Z(\mathrm i t u)>0$。于是
$$
 \left|\frac{Z_D(h+\mathrm i t u)}{Z(h+\mathrm i t u)}\right|^2
       \ge e^{-4B\tan(4B)}
                    \left(\frac{Z_D(h)}{Z(h)}\right)^2 .
$$
相应复比平方乘 $A_\eta$ 后仍在 $[-5B,5B]$ 扇形。代入母片的双流公式再用 (2)，即得 (1)。

## 在原格和实际切线上移动

对三维最近邻自由盒，站镜可取坐标镜或面对角镜。坐标键镜上每条自镜边可分成两段，各取双曲正切为原边双曲正切平方根的键。消去新站后原律不变，(1) 对老站仍成立，$S$ 的全正相位按新站读。

设有限虚源支在 $Q_{r/4}(o)$，$r\ge 4$，镜面整个位于 $Q_r(o)$ 外，$o$ 在 $L$。给定 $P=\partial Q_r(o)$ 后，镜面与内源条件独立。更直接地，在任意对称大宿主中 $\Phi_S\le\Phi_{P\cup S}=\Phi_P$。第一步是实场相位单调，第二步是 $P$ 钉定后的最近邻分隔。若使用键镜，将 $P$ 选在插点层内侧即可。故由[清环屏障 (1)][barrier]，存在模型常数 $c,C>0$，在原格上
$$
 \boxed{\quad
     g_r J(v)\le c
        \ \Longrightarrow\
       q_z(v)-q_{\theta z}(v)\ \ge\
      \big(1-C(g_r J(v))^2\big)[G(z,v)-G(\theta z,v)] .
 \quad}                                                           \tag{3}
$$
这里 $J(v)=\ell(\sin\sigma(v))/M(v)$ 用原格单位，$g_r$ 是轴二点平方根。取 $r$ 为整格半径即可。先在有限对称宿主比较，再自由耗尽，$P$ 与源固定，故不需给定整张无限镜面的条件律。

在实际切线上先选固定非负有界紧支体窗 $v$ 且 $F(v)<1$，以共同磁单位读 $g(r)J(v)$，在 (3) 中门槛可留严格余量。按[远端磁荷传递 (2)–(3)][charge]及分离核收敛，取非负光滑窗 $f$ 支在近侧并与源正距，用它加权 $z$ 后可将 (3) 传为
$$
 \boxed{\quad
     m_f(v)-m_{\theta_* f}(v)\ge
       \big(1-C(g(r)J(v))^2\big)
              E[X(f-\theta_* f)X(v)] ,
 \quad}                                                           \tag{4}
$$
其中 $m_f(v)=-D_f\log E e^{\mathrm i X(v)}$。物理长度下只须源在内盒且分隔壁与镜面有严格间隙。镜面可先取坐标镜，用趋近的格镜逼近，再用切线欧氏不变性取任意法向。举例，若源支在欧氏球 $B_{r/4}(o)$，镜面到 $o$ 的距离大于 $r$，在适当坐标下已有所需间隔。故当 $g(r)J(v)$ 足够小，外侧沿任何从 $o$ 发出的射线向外移动同一径向非增小探针，探针半径至多 $r/4$，中心距离大于 $r$ 后读数非增。比较两处时使用它们的垂直平分面。即使探针与镜面相交，近端探针减远端探针也是镜奇函数，在近侧非负，可用非负光滑窗逼近它在近侧的限制后代入 (4)。二点严格性可从[径向谱][spectrum]读取。

## 尚缺的角域

若只有镜像对称，连同侧键不小于交叉键都未要求，单站源即有反例。在两对站 $a,a',z,z'$ 上只接同强正键 $az',a'z$，角 $0<v_a<\pi/2$，则 $q_z=0$ 而 $q_{z'}>0$。此例不涉及真分隔镜或三维全格。

即使是分隔镜，$\Phi_S$ 也不能仅凭整图首根前假定很小。[09 端三对稿](../../20261211-ising-c4-09/cosine/fold.md)在差角很少时无需这项。[反实场导数反例](../../20261211-ising-c4-09/cosine/obstruction.md)并未否定 (1) 左侧的无门槛非负性。这里取得的是有小相位余量时与零场差的逐方向比较，尚未给 $g_rJ(v)$ 任意大时的近场线性下盖。

[tube]: ../../20261211-ising-c4-09/tube.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[sector]: ../../20261211-ising-c4-05/zero/martingale.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[spectrum]: ../../20261211-tangent-uniqueness/rigidity/inverse.md
