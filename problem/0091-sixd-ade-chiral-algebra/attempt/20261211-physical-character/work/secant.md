# 限制模空间上的两个取值足以分离电流

这里仅使用 [BRvR 第 4 节](https://arxiv.org/html/1404.1079v2#S4) 的限制复模空间 $\mathbb C^\ell/W$ 上指定 Casimir 与基本多项式的对应。把该指派理解为在一个真实二平面上，取该平面的复零长极化时真空值为 $f_i(v+iw)$。这比只给实共线值多，范围小于任意非共线真空的全体极化字典。下述推论不需要慢变化的态，不使用未知算符的真空字典。

## 有限差商

在[真实 R 轨道](orbit.md)所用的两个正交中性方向 $n,n'$ 取
$$
 \phi_\lambda=v n+\lambda x n',\qquad v\text{ 正规},\quad x\in E .
$$
用该文的 $P,U$。$A_\pm=n\pm i n'$ 是对称双线性配对下的两个零长极化。两者与 $P,U$ 都正交。取复化 R 生成元
$$
 L_\pm y=U(A_\pm,y)-A_\pm(U,y).
$$
$L_\pm^2=0$，且 $L_\pm\phi_\lambda=U(v\pm i\lambda x)$。在秩 $h$ 的最高标量 $a(P)$ 上施加 $h$ 次 $L_\pm$，除以 $h!$。真空值恰是 $a(A_\pm)$ 的真空值，取作用在场值上的正号。用 [R 通量领阶](orbit.md) 的相同论证得到
$$
 \omega_{\phi_\lambda}\big(a(A_\pm)\big)
 =p_{\phi_\lambda}(a)(v\pm i\lambda x).
\tag{1}
$$
通量均放在严格相隔的同尺度壳上。这里只要求 $a(P)$ 的最小允许项和 R 流作用，不要求它们在真空改变下可微。

对指定 $w_i$，两式左边是 $f_i(v\pm i\lambda x)$。两种极化由同一 $SO(5)$ 轨道及同一实二平面指派得到。**右边的多项式完全相同**，故相减再除以 $2i\lambda$，只对多项式自变量取差商。由正规点首项系数的连续性，
$$
 p_{v n}(w_i)(v)=f_i(v),\qquad
 d p_{v n}(w_i)|_v=df_i|_v .
\tag{2}
$$
对辅助模量 $\lambda$ 无需有任何连续模的定量界，也不需对系数求导。

## 可直接使用的后果

* 在任一正规实 $v$，Chevalley Jacobian 给出 $p_{v n}(w_i)$ 的梯度在 $v$ 张满。可直接在[仿射分离](affine.md)取 $Y=v$。因此固定真空上的非负模映射及其单射性不再依赖慢构型或单值性。得到无条件于零模延拓的较粗上界 $\dim V_h\le [q^h]\prod_{m\ge1}(1-q^m)^{-\ell}$。本句仍需[弱低能展开](band.md)及相应 Ward。
* 在有非负模相容性后，$p M(T)=x\cdot x/2$，见[单值性](monodromy.md)。由二阶极点的一次无导数收缩，
$$
 pM\big((w_i)_{(1)}w_j\big)(v)=df_i(v)\cdot df_j(v).
$$
* [旧 PBW 下界](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/physical-pbw-theorem.md) 的线性软系数非退化也可在此处理。取实际共线真空 $vn$，极化 $A_\pm$。同一 $p_{vn}(w_i)$ 在 $v$ 的一次导数由 $h-1$ 个 R 闭壳及一条相隔的标量测试读出。完整 R 作用下，对最低项作 $h-1$ 次常位移，其余各项维数过高，见[局域流作用](current-map.md)。等价地，最高标量零导数函数在该真空的形式邻域只依赖最高方向的涨落，复化 R 旋转将其移到 $A_\pm$。下面给出线性系数的直接说明。

令 $P(t)=P+tA_+$。对 $a(P(t))$ 的单标量项，短化迫使每个 Cartan 的极化为 $P(t)$，即 $G(t)=g(t)\otimes P(t)$。最高权的 $a(P)$ 在中性真空的局域符号无低于 $2h$ 的项。$t^{h-1}$ 的系数来自 $h-1$ 个破缺 R 常位移，故沿 $P$ 的分量是 $dp_{vn}(a)|_v$，且更低次为零。另一方面 $G$ 为至多 $h$ 次多项式，沿 $P$ 取分量说明 $g$ 为多项式，沿 $A_+$ 取分量说明 $\deg g\le h-1$。故 $G_h=dp_{vn}(a)|_v\otimes A_+$，正是 $a(A_+)$ 的单标量项。$A_-$ 同理。这里 $G$ 的指标为对标量插入取值的余向量。对 $w_i$ 用 (2) 即得旧论证实际用到的梯度。这一步只需共线点及其邻近的二平面检验。

## 限制

(2) 是在各自基点的一阶结论。它不决定 $p_{v n}(w_i)(y)$ 在任意 $y$ 的值，也不声称四阶极点具有 Weyl 不变性。多项式可以加在 $v$ 处二阶消失的齐次项而不改变 (2)。[中性轨道](neutral.md)与[单值性](monodromy.md)给出进一步的全局论证。若只取实共线指派，在那条路线中须先证明共同轨道，再以代数独立性分离电流。
