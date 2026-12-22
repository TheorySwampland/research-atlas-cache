# 从一份无色总流区分两个远处的植入起点

在[四臂植入律](planted-current.md)中固定有限自由宿主及四个有标签外端 \(a_i\)，记 \(g(u,v)=\langle\sigma_u\sigma_v\rangle_H\)，\(t_x=\prod_i g(a_i,x)\)。根在 \(x\) 时，完整无色整数报告的概率是 \(P_x(M)=\mu(M)C_x(M)/t_x\)。各根、各配对使用同一单位编号和 \(\mu\)。下文归一式只在 \(t_xt_y>0\) 时使用。

对任意候选 \(x,y\) 有
\[
 \sum_M\mu(M)\min(C_x,C_y)\ \ge\ g(x,y)^2\sqrt{t_xt_y}.                       \tag{1}
\]
因此完整报告的 Hellinger affinity \(\sum_M\sqrt{P_xP_y}\) 至少为 \(g(x,y)^2\)。还可计入外端的方向性。将 \(r_i=g(a_i,y)/g(a_i,x)\) 按从大到小排序，右边可再乘 \(\sqrt{r_1r_2/(r_3r_4)}\)。树上若从 \(x\) 至 \(y\) 的整段将四端固定分作左右各二，两枚比值为 \(g(x,y)^{-1}\)，另两枚为 \(g(x,y)\)。于是归一 affinity 恰为一；两种起点生成的完整无色整数报告同律。一般图上，可能由一个标签相关的二元测试取得的区分能力同样受到 (1) 限制。

## 双真空删簇与逐组换源

在 \(ab+0\) 的两色总流中取包含两枚有标签源的根 \(K\)；两端重合时保留该站的分量。令 \(B_{ab}=g(a,b)\Pr^{ab,0}(x,y\in K)\)。固定这两色每边总整数，沿一条 \(bx\) 路换色，把两个扇区变成 \(ax,bx\)。反方向同样可行，故 \(B_{ab}=g(a,x)g(b,x)\Pr^{ax,bx}(y\in K_x)\)。给定四条植入磁臂的配对 \(ij|kl\)，若两组的总图各自都连通 \(x,y\)，在每组的一条确定 \(xy\) 路上翻色，全部四个源起点即从 \(x\) 移至 \(y\)。这份计数在两个根扇区中完全相等，且逐 \(M\) 小于等于 \(\min(C_x,C_y)\)。把两组独立的真流积分，这份公共质量就是 \(B_{a_i a_j}B_{a_k a_l}\)。

若观察者还知道这个**单一配对**的两组完整整数和，该公共质量就是两根未归一报告质量逐项取小后之和。因为给定一个配对的组和，可行的两色单位拆法数是固定仿射循环空间的大小；两根都可行时数目相同，其中每组均须连通 \(x,y\)。从有标单位只读回整数时，各边的组标号选择给与候选无关的组合因子。故对应两组报告的归一 affinity **恰为** \(B_{a_i a_j}B_{a_k a_l}/\sqrt{t_x t_y}\)。只看四臂总和会合并一些记录，使重叠增大。

在双真空里揭出 \(y\) 的整个分量，余域记为 \(D_y\)。令 \(h_a=g^{D_y}(a,x)\)，若 \(a\) 或 \(x\) 被删则定义为零（即使两端重合）。给定所揭分量、内部整数及所有向外零键，外部是两份独立自由真空。因此，在 \(ax,bx\) 的源根避开 \(y\) 的记录上，源都在余域，外部配分比是 \(h_a h_b\)。同理对仅有一对 \(ax\) 源的情形，余域费用为 \(h_a\)，其访问 \(y\) 的费用经一次换源等于 \(g(a,y)g(x,y)\)。得到
\[
 B_{ab}=g(a,x)g(b,x)-E_{00}(h_a h_b),\qquad
 g(a,x)-E_{00}h_a=g(a,y)g(x,y).
\]
写 \(u=g(a,y)g(b,x),v=g(a,x)g(b,y)\)。由 GKS，\(0\le h_a\le g(a,x)\)，对 \(b\) 同样成立。展开两因子差，从下方分别只取一份磁腿损失，从上方取两份损失之和，便有
\[
             g(x,y)\max(u,v)\le B_{ab}\le g(x,y)(u+v).                         \tag{2}
\]
对两组相乘，\(\max(u,v)\ge\sqrt{uv}\) 给 (1)。把最大的两枚 \(r_i\) 分在不同组即得方向性加强。这些估计也容许同站磁端。[原双真空删簇一访、两访式](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md) · [一般删簇换源](https://arxiv.org/pdf/1912.07973)

## 在原五盒上按距离积分

使用[有足额磁权的记录尺度和分离五盒](planted-scale.md)。\(D\) 为内置的起点盒，距自由宿主边界至少固定倍数的 \(W\)。令 \(F_{\boldsymbol a}=\prod_i f_{a_i}\) 并限四端到四个磁盒内，\(T_{\boldsymbol a}=\sum_{x\in D}t_x\)，\(T=\sum_{\boldsymbol a}F_{\boldsymbol a}T_{\boldsymbol a}\gtrsim W^3 G^4\)，其中 \(G=\langle F^2\rangle_H\)。固定盒及窗形常数在下文省略。MMS、宏观分离及记录性给 \(g(a_i,x)\le C G\)，因此 \(u_x=\sqrt{t_x}\le C G^2\)。对四端元组求和时 \(\sum F_{\boldsymbol a}\le1\)。于是
\[
 \sum_{\boldsymbol a}F_{\boldsymbol a}(\sum_x u_x)^2
 \ge cG^{-4}\sum_{\boldsymbol a}F_{\boldsymbol a}T_{\boldsymbol a}^2
 \ge cW^3 T .                                                                     \tag{3}
\]
个别端点元组不需要各自有磁腿下界。

对 \(1\le s\le c_0W\) 用边长至多 \(s\) 的小盒分割 \(D\)，盒数至多 \(C(W/s)^3\)。同盒电荷平方和至少为 \(c(s/W)^3(\sum u_x)^2\)。另一方面按格移做 Cauchy–Schwarz，距至多 \(s/L\) 的电荷乘积和至多 \(C(s/L+1)^3\sum u_x^2\)。结合 (3)，固定足够大的 \(L\)，在所有 \(2L\le s\le c_0W\) 上均有
\[
 \sum_{\boldsymbol a}F_{\boldsymbol a}
 \sum_{s/L<|x-y|_\infty\le s} u_xu_y\ \ge c s^3 T .                            \tag{4}
\]
对上述内点和尺度，在宿主内取以 \(x\) 为中心、半宽为 \(c_1W\) 的自由立方体。取 \(c_0\) 足够小，六个面像均离 \(x\) 至少 \(c_2W\)，故六面比较给 \(g^H(x,y)\ge[q(3s)-Cq(c_2W)]_+\)，\(q(r)=g_\infty(0,\lfloor r\rfloor e_1)\)。该步确保用的是有限宿主内的平方比较。[六面反射的逐点式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

在 \(A(n)=n^{3/2}q(n)\) 有界的分支，已有整个尾部 \(q(n)\asymp n^{-3/2}\)，故可令 \(g^H(x,y)^2\ge c s^{-3}\) 于这些壳。由 (1)、(4)，每个 \(L\) 进位的距离档都付出 \(cT\) 的两候选未归一重叠。令 \(B_t=\sum_{|z|_\infty\le t}g_\infty(0,z)^2\)；在一般记录列，按 (4) 的同一批环求和，也得
\[
 \frac1T\sum_{\boldsymbol a}F_{\boldsymbol a}
  \sum_{|x-y|_\infty>r}\sum_M\mu(M)\min(C_x,C_y)
 \ \ge\ c[B_{c'W}-B_{C'r}]-C A(W)^2,\qquad 1\le r\le c'W/C'.                 \tag{5}
\]
这里取 \(s=L^j\)；几何层之和 \(\sum s^3 q(3s)^2\) 由 MMS 和轴向单调性控制所列泡壳。平方时的像损失累计至多 \(C W^3 q(c_2W)^2\le C A(W)^2\)，有限小格的常数由 \(A(W)\ge c\) 吸收。纯平方情形的直接壳估计给 \(c\log(W/r)-C\)。相反，固定一个配对并读两组整数和，由 (2) 上界及各腿 \(\le CG\) 得它的未归一 affinity 对全部有序 \(x,y\) 积分至多 \(CT B_{CW}\)。两组报告的二点重叠在 \(B_{cW}\gg A(W)^2\) 时已经付出泡图量级，完整无色报告也承受 (5) 的下界。

## 输入一个报告，按次序猜根

给出外端和总流后，可按任意可见顺序猜候选。对每一无序对，若先猜 \(y\)，在真实根为 \(x\) 时付出 \(C_x\) 的未归一质量；反序付 \(C_y\)。按 \(C\) 降序可同时把每一对费用减到较小的一项，平局任意。因此最优规则在猜中前所列、且离真根超过 \(r\) 的候选数期望，恰等于 (5) 左侧的一半。以往失败的逐个反馈沿全失败分支也产生一个次序。取 \(r=0\) 再加一得到普通平均猜测次数。此式约束平均次数，仍容许首猜有正常数成功率。

再令 \(\widehat X\) 是报告的任意单点估计，容许独立辅助随机性。在 \(2r<|x-y|_\infty\le s\) 时，至少一端的估计误差超过 \(r\)，因而 \(\min(C_x,C_y)\) 至多为两个误差端加权之和。每个端点只与 \(O(s^3)\) 个站配对。取 \(s=2L(r+1)\)，用 (1)、(4) 并吸收常数，得到
\[
 \Pr_\star(|X-\widehat X|_\infty>r)
 \ \ge\ c[q(C(r+1))-C' q(c_2W)]_+^2,\qquad 1\le r\le cW.                 \tag{6}
\]
对二进尺度乘 \(r^3\) 相加（对每个误差样本，右侧用到的 \(r^3\) 之和至多为其误差立方的常数倍），给
\[
 E_\star|X-\widehat X|_\infty^3\ge c B_{c'W}-C A(W)^2.                    \tag{7}
\]
在有界 \(A\) 分支，缩小 \(c\) 可使 (6) 右边至少为 \(c'(1+r)^{-3}\)，从而三阶误差至少 \(c'\log W-C\)，每个固定 \(p>3\) 的 \(p\) 阶误差至少 \(c_p W^{p-3}\)。有限低尺度误差由常数吸收。取 \(\widehat X\) 为同一报告独立抽出的后验根，(6)、(7) 直接适用于一份报告中的两枚后验样本位移。

## 观测总流前的稀疏化

允许已知外端后把候选 \(x\) 的先验强度乘以任意 \(0\le\lambda_{\boldsymbol a,x}\le1\)，记所留磁质量为 \(T_\lambda=\eta T>0\)。新的报告后验正比于 \(\lambda_x C_x\)。由
\[
 \min(\lambda_x C_x,\lambda_y C_y)\ge\lambda_x\lambda_y\min(C_x,C_y)
\]
可用 (1) 和电荷 \(\xi_x=\lambda_x\sqrt{t_x}\)。由各腿上界及端点和的 Cauchy–Schwarz，
\[
 \sum_{\boldsymbol a}F_{\boldsymbol a}\left(\sum_x\xi_x\right)^2
 \ge c G^{-4}T_\lambda^2\ge cW^3\eta T_\lambda .
\]
这里要处理任意稀疏集，直接使用累计层。对任意非负电荷 \(\xi\) 支持在 \(D\) 上，取 \(s_j=2^j\le c_0W\)，\(h_j=[q(3s_j)-Cq(c_2W)]_+^2\)，最后补 \(h_{N+1}=0\)。像界和单调性给
\[
 (g^H(x,y))^2\ge\sum_{j=0}^N(h_j-h_{j+1}){\bf1}_{|x-y|_\infty\le s_j}.
\]
在各层分盒用 (4) 之前的同盒平方下界，分部求和得
\[
 \sum_{x,y}\xi_x(g^H(x,y))^2\xi_y\ \ge\
 \frac{c}{W^3}\big[B_{c'W}-C A(W)^2\big]_+\left(\sum_x\xi_x\right)^2 .    \tag{8}
\]
具体地，\(\sum_j s_j^3(h_j-h_{j+1})\ge(1-2^{-3})\sum_j s_j^3 h_j\)，像误差的几何和仍为 \(O(A(W)^2)\)。一切电荷都在原有限宿主比较。

计入对角线，最优平均猜测次数是 \(1/2\) 加全部有序两候选未归一取小质量除以 \(2T_\lambda\)。于是
\[
 E_\lambda\,\mathrm{rank}_{\mathrm{opt}}
 \ \ge\ \tfrac12+c\eta [B_{c'W}-C A(W)^2]_+ .                            \tag{9}
\]
在有界 \(A\) 情形，预选候选若要求平均猜测数有界，则最多保留 \(O(1/\log W)\) 的磁质量。在一般记录列，若 \(B_{c'W}/A(W)^2\to\infty\)，保留 \(\eta A(W)^2\ge c\) 已迫使平均猜测数发散。这个结果允许先验筛选依赖四枚可见端点；依赖总流的筛选以及有限次数猜中概率，须由更细的后验信息分析。

一个有限信息模型把最后的区别定量化。取边长 \(W=2^n\) 的三维环面，根均匀；独立抽尺度 \(s=2^j\), \(0\le j\le n\)，概率正比于 \(s^{-3}\)。报告尺度、均匀平移的边长 \(s\) 格块分划及根所在块。对距 \(r\le W/4\) 的两固定根，报告的归一取小质量和 affinity 都等于两站在同一块的概率。\(s\le r\) 时此概率为零，\(s\ge2r\) 时至少 \(1/8\)，故逐对重叠为 \(\asymp(1+r)^{-3}\)。给定报告后在块内均匀，最优平均猜测次数是 \(E[(s^3+1)/2]\asymp\log W\)，而首猜概率 \(E[s^{-3}]\) 有正常数下界。这样，即使已知整套同阶的两点重叠上、下界，仍能同时出现逐壳损失和恒定首猜成功率。这一例子只检验从二点估计推断首猜的逻辑。

[有限图有理数核验](check_origin_overlap.py) 在四站五键、五种不等耦合上，用自旋配分和与边支集的容斥求得无限整数流的精确权重，另对每键总整数最多二的 24 份满足总源的报告，以逐单位四色计数复核单配对的逐报告重叠和合并后的方向。全支集检验遍历含重合标签的 256 组 \(a,b,x,y\)、六组四臂根对，并检验排序恒等式。
