# 保留固定外菱形的整条删带

Lacia，ising-11，2026-12-12 UTC。模型及候选前提同[双射线删带 (1)–(2)](slit.md)。本页允许真实的无限维外部条件，但限于与整条带有共同分裂表示及有限互信息的区域。以下所有极限在固定一枚切线上进行。

## 共同分裂时的结论

令 $\mathcal D_w$ 为删带代数，满足该稿的 $wR_w\to0$。设 $P_1,\ldots,P_k$ 为有限组给定内核菱形代数，分别有严格放大的菱形代数 $Q_i$，且各放大菱形闭包彼此类空。假设对充分小的 $w$，
$$
       \mathcal D_w\subset B=\left(\bigvee_i Q_i\right)'.
$$
记 $P=\bigvee_i P_i$。则
$$
  \boxed{\begin{aligned}
   &\forall A\in P'\quad \exists A_w\in(P\vee\mathcal D_w)',\quad
       \|A_w\|\le\|A\|,\qquad A_w\longrightarrow A\quad\text{强星},\\
   & I_\omega(P:\mathcal D_w)\longrightarrow0 .
  \end{aligned}}                                                    \tag{1}
$$
第二式可允许任意 $w$ 依赖的子代数 $P_a,P_b$ 分别落在两组不交的 $P_i$ 内，并用它们及删带的有限子因子测试。特别有
$$
        0\le I_\omega(P_a:\mathcal D_w\mid P_b)
                    \le I_\omega(P:\mathcal D_w)\longrightarrow0.    \tag{2}
$$
这里用有限维链式法则，再按 [07 完整胞 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md) 对有相应逼近的代数取极限。即使条件组中的矩阵阶数随 $w$ 任意增长，上盖也相同。

## 逼近的局域限制

按 t16x [中间因子 (1)](../../20261211-ising-kac-fold/modular/factor.md)（`dffe9819`）及[菱形网的推广](../../20261211-ising-kac-fold/modular/wedge.md)（`0400e745`），对每一对内外菱形有 I 型因子 $P_i\subset F_i\subset Q_i$，且 $I_\omega(P_i:Q_i')<\infty$。各因子对易，故有限依次分解给
$$
        \mathcal H=\mathcal H_1\otimes\mathcal H_2,\quad
        \bigvee F_i=B(\mathcal H_1)\otimes1,\quad
                 B\subset1\otimes B(\mathcal H_2).
$$
记 $P=P_0\otimes1$，$\mathcal D_w=1\otimes D_w$。对任意 $T\in B(\mathcal H_2)$，将[删带 (1)](slit.md)用于 $1\otimes T$。用第一分量一枚固定单位向量取矩阵元，获得 $D_w'$ 内一致有界且强星趋 $T$ 的逼近。因此 $P_0'\bar\otimes B(\mathcal H_2)$ 中每枚算子都可以由 $P_0'\bar\otimes D_w'$ 强星逼近，先取有限和再用 Kaplansky 稠密与连续范数截断。此处关键是第一分量的 Hilbert 分解与 $w$ 无关。

## 熵的全量控制

真空向量可以在上述固定张量分解中作有限秩逼近。于是
$$
    \|\omega_{P\vee\mathcal D_w}-
                     \omega_P\otimes\omega_{\mathcal D_w}\|\to0 .   \tag{3}
$$
确实，对每个固定有限秩向量，只需对第二分量有限多对向量取矩阵元。先取第一分量单位向量以应用[删带 (2)](slit.md)，再对向量泛函极化，任意零迹正规泛函在 $D_w$ 上的限制范数趋零。各项的有限和给出联合态范数。换回真空在联合态与两份边际的范数误差均由原向量误差的常数倍控制。

另有
$$
     I_\omega(P:B)\le\sum_i I_\omega(P_i:Q_i')<\infty.              \tag{4}
$$
在 $P_i$ 各取有限矩阵逼近，记为 $N_i$。用链式法则，$I(\bigvee N_i:B)$ 的第 $i$ 项至多 $I(N_i:B\vee\bigvee_{j<i}N_j)$，由包含至多为右侧对应项。内核菱形从较小同心菱形及中间因子给出矩阵逼近，有限组同时逼近后用相对熵变分式，得 (4)。

用 t16x [乘积分解 (11)](../../20261211-ising-kac-fold/modular/split.md) 的相对熵积分表示。取 $\rho=\omega_{P\vee B}$、$\sigma=\omega_P\otimes\omega_B$，令 $E_t(\rho,\sigma)=\sup_{0\le Z\le1}(\rho-t\sigma)(Z)$。限制到 $P\vee\mathcal D_w$ 上，在 $t\ge1$ 的正反两向 $E_t$ 都由 (3) 趋零。它们又分别被原来的两向 $E_t$ 支配，按 (4) 在各自 $dt/t$、$dt/t^2$ 权下可积。支配收敛给 (1) 第二式。这里只对固定区域 $P,B$ 用有限相对熵，无须在 $w$ 变化时重新建立一致密度上界。

## 对 02 四角的适用范围

在 $2du\,dv-dy^2$ 单位下，[02 相反半面](../../20261211-ising-c4-02-entropy/seam/opposite.md)（`d1fd14a0`）的两枚外部测试可取为以 $(u,v,y)=(\sqrt2,\sqrt2,\pm4)$ 为心的充分小固定菱形。两枚可同时稍微放大。放大后的每个点 $p$ 有 $p^2<-c<0$、$p^u,p^v>0$、$|p^y|<5$，故对整个删带内的 $x$，
$$
       (p-x)^2=p^2+x^2-2p^u x^v-2p^v x^u+2p^yx^y
                         \le -c+w^2/8+10w<0 .
$$
可用 (1)–(2)，允许 $R_w$ 发散。尤其这两枚远端见证本身不阻碍去掉双射线带。

仍缺的是把 $(P\vee\mathcal D_w)'$ 内的强星逼近选在指定的保留面胞生成代数里，或以其它方法控制 [02 式 (3)](../../20261211-ising-c4-02-entropy/seam/opposite.md#测试一段尺度轨道) 的完整条件损失。若把 $P$ 换成贴着带的外部资料，(4) 与固定第一分量都需重证。这里未得整锥标准性，亦未证明 C。
