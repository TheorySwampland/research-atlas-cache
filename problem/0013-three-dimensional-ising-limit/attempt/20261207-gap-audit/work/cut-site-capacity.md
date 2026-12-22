# 把磁根积分掉，只查一张普通 FK 图上的割点

取 [双体窗](two-block-current.md) 的自由宿主 \(H\)、零场非负磁窗 \(X,Y\) 和 \(F=X+Y\)。写 \(g_{zw}=\langle\sigma_z\sigma_w\rangle_H,\ G=\langle XY\rangle_H>0,\ V=\operatorname{Var}_\infty F\)，\(A_z=\langle X\sigma_z\rangle_H,\ B_z=\langle Y\sigma_z\rangle_H\)。单独抽一张普通零场自由 FK 图 \(\omega\)。每枚簇的 \(X\) 质量是它所含的原 \(X\) 窗权和。给定固定 \(\epsilon>0\)，令 \(S_\epsilon(\omega)\) 包含这样的物理站 \(z\)：只删这个站及其相邻边，就会把原先同一簇断成至少两个分量，而且其中两个各有至少 \(\epsilon\sqrt V\) 的 \(X\) 质量。可只保留预先指定区域内的这些站。

对确定集 \(S\)，定义可用原二点计算的量
\[
 H_{XY}(S)=\sup_{\lambda_z\ge0,\ \operatorname{supp}\lambda\subset S}
 \frac{\big(\sum_z\lambda_z A_zB_z\big)^2}
 {G\sum_{z,w}\lambda_z\lambda_w\,g_{zw}(A_zB_w+A_wB_z)}.
\]
舍去分母为零的权，空集取零。原无限图中有
\[
 \boxed{\displaystyle d_\infty(F)\ge
          16\epsilon^2\,\frac GV\,E_{\rm FK} H_{XY}(S_\epsilon).}    \tag{1}
\]
右侧的随机性全部来自一份普通自由 FK 图。在镜像对称盒中，交换两窗可另加一份等大的下界。这个充分条件选的是一枚能截断大磁质量的物理站；一枚根同时删掉多站产生的切断也能贡献完整四阶，所以 (1) 可能只取到一部分。

## 两站访问的平方余项

按权 \(f_x k_y g_{xy}/G\) 选两窗的实际端点，取一份 \(xy\) 源电流加独立的无源电流，令 \(K\) 为两色实并图中带源的完整分量。对任意 \(z,w\)，记 \(\delta_K(z,w)=g_{zw}-g_{H-K}(z,w)\)。删域二点只要有一端已删便取零；尤其 \(g_{H-K}(z,z)=\mathbf1_{z\notin K}\)。有
\[
 \Pr(z\in K)=\frac{A_zB_z}{G},\qquad
 \Pr(z,w\in K)+E[\delta_K(z,w)^2]
     =\frac{g_{zw}}{G}(A_zB_w+A_wB_z).                               \tag{2}
\]
为证，先固定不同的 \(x,y\)。一站式是切换 \(y,z\) 两源。两站在双流并图的同一分量中，其概率乘 \(g_{xy}\) 为 \(\langle\sigma_x\sigma_y\sigma_z\sigma_w\rangle g_{zw}\)，由双流换 \(z,w\) 两端而得。若这个连通发生在 \(K\) 外，给定 \(K\) 后，剩余图上的两色都是独立真空，条件连通率准确是 \(g_{H-K}(z,w)^2\)；若一端在 \(K\) 则这项为零。另由带源分量的删域式，
\[
 E[\delta_K(z,w)]=
 {-\kappa_4(\sigma_x,\sigma_y,\sigma_z,\sigma_w)\over2g_{xy}} .
\]
这是将第二对源 \(z,w\) 留在 \(K\) 外的换源分解。把穿孔二点平方展开为 \((g_{zw}-\delta_K)^2\)，四阶项恰好抵消。按两端实际磁权平均即得 (2)。当 \(z=w\) 时，左边两项都等于 \(\Pr(z\in K)\)。[完整根的删域式](one-sided-star-response.md) · [一站磁根占据与换源](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/separator-root-occupation.md)

现在固定 \(S\)，对 \(N=\sum_z\lambda_z\mathbf1_{z\in K}\) 使用 \(\Pr(N>0)\ge(EN)^2/EN^2\)。(2) 中的平方余项非负，故 \(\Pr(K\cap S\ne\varnothing)\ge H_{XY}(S)\)。这是在同一个源根上计算两次访问；没有引入独立访问的假定。

## 为什么切开单站就能支付原四阶

在独立的 \(\omega\) 上令 \(Q=\sum_C x_C^2\)，其中 \(x_C\) 为 \(X\) 质量。将 \(K\) 的所有站及相邻边从这张已抽到的图中删除，按实际剩余分量重新计 \(Q'\)，保留未删的原窗权。冻结的剩余边随机支配 \(H-K\) 上的自由 FK，故
\[
 E_{\rm FK}(Q-Q'\mid K)\le \operatorname{Var}_H X-
                                \operatorname{Var}_{H-K}X_{\bar K}.
\]
对完整磁根求平均，右边乘 \(2G\) 恰为 \(-\kappa_H(X,X,X,Y)\)。它在 \(-\kappa_H(F,F,F,F)\) 中有四个非负的相同槽位。若 \(K\) 命中 \(S_\epsilon\)，只删命中站时的平方和损失已经至少为 \(2\epsilon^2 V\)，以后再删任何站只会让 \(Q'\) 更小。即使命中的两块后来又被切碎，先支付的损失也仍保留。这给出 (1)。同一未归一负四阶可沿铁磁增键传到全格。[冻结保留边和实际穿孔图的区分](../../20261205-fk-overlap-growth/work/retained-response.md)

这里还可以严格排除一种看似足够的来源。记 \(\alpha_C\) 为原簇中直接落在 \(K\) 上的 \(X\) 质量。未考虑碎裂时，每簇平方和的损失至多 \(2x_C\alpha_C\)。由独立性和 (2) 的一站式，
\[
 E\sum_C x_C\alpha_C = G^{-1}\sum_z f_z A_z^2 B_z .
\]
固定形状的原窗在窗支撑上有 \(A_z,B_z\le C V\)，故乘回四阶原系数 \(8G/V^2\) 后，这份直接损失只给 \(O(V)\to0\)。该归一上界不需 \(G/V\) 额外有下界。即使一次实验在小宽度主要读到直接损失，也不能将这部分当作极限正量。冻结图中真正值得保留的是除了删除窗权本身以外的**物理碎裂**。[有限窗二点势比较](finite-source-return.md)

## 一张普通图的二点容量

若在所选区域 \(A_z,B_z\) 及 \(G\) 都介于 \(cV\) 与 \(CV\) 之间，则
\[
 H_{XY}(S)\ \ge\ c'\, V\,\operatorname{cap}_g(S),\qquad
 \operatorname{cap}_g(S)=
 \sup_{\lambda\ge0,\ \operatorname{supp}\lambda\subset S}
 \frac{(\sum_z\lambda_z)^2}{\sum_{z,w}\lambda_z\lambda_w g_{zw}}.     \tag{3}
\]
在带裕量的磁腿增长步，可把检测区域取在离两窗都至多固定小倍 \(R\) 的内区，沿用反射比较给两条磁势下界；也可以一直使用不要求这些简化的 (1)。于是只要在无界磁腿尺度上证明
\[
                 E_{\rm FK}\,[V\,\operatorname{cap}_g(S_\epsilon)]
                          \ \ge\ c_\epsilon>0                        \tag{4}
\]
即得原磁场的非高斯子列。它要求割点的空间散布足以被一枚独立磁根碰到。只证有一枚割点，或只证一枚簇有大磁质量，不够提供这个下界。对每张图，\(\operatorname{cap}_g(S)\le |S|\)；反向可直接试均匀权或空间分散的权。抽样的计数 \(V_H|S|\) 只作容量**上界**的有限盒读数。此前对确定深孔已有用热桥估穿孔磁损的容量界；这里使用普通 FK 图自身产生的可断点，并先对独立根积分。[确定深孔的早期容量界](../../20261205-fk-overlap-growth/work/hole-capacity.md)

还有一个只用两张普通自由 FK 图的标量判据。给独立的第二张图 $\omega'$ 取
\[
       J(S,\omega')=\sum_{D\in\omega'}|D\cap S|^2 .
\]
给定第一张图，$E_{\omega'}J=\sum_{z,w\in S}g_{zw}$。在 (3) 中先试均匀权，再在所有第一张图上用 Cauchy–Schwarz，故
\[
        E\operatorname{cap}_g(S)\ \ge\
        \sum_b \frac{(E[|S|\mathbf1_b])^2}
                         {E[J(S,\omega')\mathbf1_b]}.                 \tag{5}
\]
这里 $b$ 是任意固定的一组第一图记录分桶；只有一个桶也成立，空桶贡献取零。因此 $V(E|S|)^2/EJ$ 沿无界尺度有正下界便已足够。若按站取权时一枚割点在第二张图上与许多其他割点相连，会增加分母；这正是只知道第一图的割点总数所漏的信息。式 (5) 先对两张独立图平均分母，不能在噪声分母上逐样本取倒数。[独立有理数小图核验](check_root_capacity.py)

也能消去对检测区两条磁势分别作比较的需要。在产生 $S$ 的图之外取三张独立普通 FK 图 $a,b,c$。令 $\alpha_z$ 为 $z$ 所在 $a$ 簇的 $X$ 质量，$\beta_z$ 为其 $b$ 簇的 $Y$ 质量。置
\[
 T=\sum_{z\in S}\alpha_z\beta_z,\qquad
 J_*=\sum_{C\in c}\Big(\sum_{z\in S\cap C}\alpha_z\Big)
                   \Big(\sum_{z\in S\cap C}\beta_z\Big).
\]
条件于 $S$，这两项的均值分别为 $\sum_{z\in S}A_zB_z$ 和 $\sum_{z,w\in S}g_{zw}A_zB_w$。把 $\lambda=\mathbf1_S$ 代入 (1)，按同一第一图分桶用 Cauchy–Schwarz，得到
\[
              d_\infty(F)\ \ge\ \frac{8\epsilon^2}{V}
                       \sum_b\frac{(E[T\mathbf1_b])^2}
                                    {E[J_*\mathbf1_b]}.               \tag{5a}
\]
因此，四张**独立零场自由 FK 图**就能给出原四阶的下界，积分后的磁根与人工墙号均不参与抽样。若有限样本里分母的非零命中太少，不能将实测零分母解释为发散或作可靠下界。对 (5a) 的概率论下界取同一有限模型的真期望，统计误差需单独评估。

若多块碎裂比前两大女片的配对重要，还可以完全省去磁质量阈值。对同一 $\omega$ 中已相连的有序站对 $u,v$，令 $I_\omega(u,v)$ 为删去一站即使这一对失去连通的**内部**物理站集，剔除 $u,v$ 本身。则
\[
 d_\infty(F)\ \ge\ \frac{8G}{V^2}E_\omega
   \sum_{u,v} f_u f_v\,\mathbf1_{\{u\leftrightarrow v\}}\,
                  H_{XY}\big(I_\omega(u,v)\big).                     \tag{5b}
\]
事实上 $Q-Q'$ 可逐个原磁对计真正失去的连通。若 $K$ 命中某个内割点，该磁对必然失连，和其他磁对是否也被同一站切断无关。逐对使用 (2) 并求和即得。设 $v_X=\langle X^2\rangle_H$，按 $f_uf_v\mathbf1_{\{u\leftrightarrow v\}}/v_X$ 对观察图和磁对共同取权。在双势受控区域，(5b) 的右端至少为常数倍 $(G/V)(v_X/V)E_{\rm 磁对}[V\operatorname{cap}_g(I_\omega(u,v))]$（容量式给原四阶的下盖）。观察图上删整根后有许多小片的贡献均可由真实失连的磁对保留；用 (5b) 时只选原来本已有内割点的磁对。

## 有限范围的切口

(1) 也可容许物理宽度为固定格距的切口，绕开逐个微观割点对短路的敏感性。对检测区域每个站 $z$ 预先给一个包含 $z$ 的连通格点块 $D_z\subset H$；各块内都有一棵至多 $m$ 条原格键的连通生成树，$m$ 与 $R$ 无关。给独立 $\omega$ 定义 $S$ 为那些中心，要求删去 $D_z$ 后，磁质量平方和至少下降 $\eta V$。允许原来一枚父簇碎成很多片。令 $\rho=1-\operatorname{sech}\beta_c$，则
\[
           d_\infty(F)\ \ge\ 8\eta\,\frac GV\,\rho^{2m}\,E H_{XY}(S). \tag{6}
\]
磁根的无源色可先抽奇边，再在全部物理键上加独立 $\operatorname{Ber}(\rho)$ 偶补边，和有源色一起得到同一个 $K$。给定其余构形，事件 $z\in K$ 关于这批补边递增；使生成树上指定的所有补边开足也是递增事件，且后者的条件概率至少 $\rho^m$。两者同真时整个 $D_z$ 都包含在原磁根内。对每个 $z$ 以两者交集取代 (2) 中的一站访问，第一矩至多损一个 $\rho^m$ 因子；第二矩仍由原来的两站访问上盖。用同一个二阶矩论证即得 (6)，无须在看到根后挑选已知会成功的块。若原耦合不等可用树上最小开率。该常数适用于任意预先固定的物理宽度；将宽度随尺度送到无穷需另付修复费用。

式 (4) 仍是待证的三维输入。原磁根删整段造成的碎裂可以不经过任何单独的大质量割点；固定容量判据没有取到这部分。

[普通 FK 割点和容量的独立测量](cut-site-measurement.md) · [独立磁根删图后的碎裂](root-fragment-measurement.md)
