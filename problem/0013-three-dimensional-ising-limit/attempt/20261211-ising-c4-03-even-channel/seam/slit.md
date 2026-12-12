# 零时射线切口与实局域导数的原函数

ising-03，Lacia。2026-12-12 UTC，条件证明。固定三维最近邻临界 Ising 的任一实际磁切线，取 t16x [楔与菱形 (1)、(4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)、t13s [片迹 (1)–(3)](../../20261211-tangent-uniqueness/fk/subplane.md)、08 [实空间屏蔽 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/screen.md)及所列上游。三稿的本机 Git blob 前缀为 b5f69893、01a57bbb、2749360e。这里用真实零时圆盘代数，全部结论逐切线。没有外加实时间齐次波的局域性假设。

## 切开一条射线

用 $D_r,S_r$ 表以原点为心的零时开圆盘、开正方形，半径和半宽均为 $r$。令
\[
 Q_r=\{(t,x):|t|+|x|<r\},\qquad
 V(\mathcal R)=\overline{\mathcal R_{\rm sa}\Omega}^{\,\mathbb R}.
\]
其中 $x\in\mathbb R^2$，$\Omega$ 为真空。用 $\mathcal M$ 表零时乘法与重采样生成的代数，$\mathcal A(Q_r)=\mathcal M(D_r)$。取 $\ell_r=[r,\infty)e_1$，
\[
  O_r=\mathbb R^2\setminus(\overline S_r\cup\ell_r),\qquad
  \mathcal N_r=\bigvee_{D\Subset O_r}\mathcal M(D)
\]
只在开圆盘 $D$ 上生成。则
\[
   \boxed{\quad \mathcal N_r'\subset\mathcal M(D_{4r}),\qquad
     V(\mathcal N_r)^{\perp_{\rm Im}}\subset V(\mathcal M(D_{4r})).\quad} \tag{1}
\]
这里 $\perp_{\rm Im}$ 按复内积的虚部取正交补。第二式由标准实子空间对偶得出。确实 $\Omega$ 对 $\mathcal N_r$ 和它的交换子都循环，分别用外部一枚小菱形和中心一枚小菱形的循环性，后者与全部生成元类空。小菱形循环性亦可按楔稿中时间正能量解析和局域可加性的证明，对有限个小片乘积逐次平移得到。

验证第一式。采用[菱形的楔交](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)中从外部小方片恢复内部代数的论证，以下写出切口处所需的改动。固定 $s=3r/2$、$t=2r$，按 $S_s,S_t\setminus\overline S_s,\mathbb R^2\setminus\overline S_t$ 分面记录为 $u,e,c$。各边界与射线本身都可从片迹的测试支撑中删去，指以剩余开集上的测试作二次逼近。这由面上二点在紧集局部可积、支撑面积损失趋零得到。因而对 $B\in\mathcal N_r'$，$B$ 与 $(e,c)$ 上全部有界乘法对易。

按[乘积表示 (3)](../../20261211-ising-kac-fold/modular/split.md)，给定 $e$ 后将空间换成 $L^2(\pi(du\mid e))\otimes L^2(\pi(dc\mid e))$，换元为乘条件密度的正平方根。此密度双向有界，由片迹的条件比较。$B$ 在该表示中是第一因子上的 $B_{e,c}$。对任一充分小的正方片 $U$，若其稍大的参考片也在外部 $c$ 且同在某个 $D\Subset O_r$ 内，$B$ 与相应的重采样投影对易。该投影经换元后在第一因子上为恒等，给定其余外部记录时在 $U$ 上为到一枚严格正向量的秩一投影。取第一因子的可数有界柱向量的矩阵元，得有界函数 $b(e,c)$。乘法 $b$ 与此秩一投影对易，故 $b$ 可忽略 $U$ 内部。对有限多个互隔正距的这种方片，给定余下记录后各片联合律与条件边际乘积等价，故 $b$ 可同时忽略所有这些方片。这里只需逐个固定几何的等价性。

在固定大方框内用宽 $\delta\ll r$ 的正方格，只保留距 $S_t$ 及射线大于 $4\delta$ 的外格。将各格退缩 $\epsilon\ll\delta$，取略大参考片，满足刚才的局部条件。所余记录除 $e$、大框外部外，只有 $S_t$ 边缘和**框内射线**宽 $O(\delta)$ 的邻带，以及有限网格宽 $O(\epsilon)$ 的邻带。对于与整面有正距的固定紧支体窗目标，给定 $e$ 后，由[片迹 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)这些邻带的附加信息趋零。先固定方框和 $\delta$ 送 $\epsilon\to0$，再送 $\delta\to0$，最后增大方框。射线部分在每个框内只有有限长度，费用为 $C_{\rm 框}\delta^{2\alpha-1}$，其中 $\alpha>1/2$。同稿的远域项支付框外记录。由条件 Pinsker 不等式，$b-E[b\mid e]$ 与这类有界体柱函数正交。它们在原场二次空间稠密，故 $b$ 只依赖 $e$。取共同版本即有 $B_{e,c}=B_e$。以 $S_s$ 为更新域、$S_t$ 为参考域的投影连同 $(u,e)$ 的乘法生成全部这种纤维算子，见[中间因子稿](../../20261211-ising-kac-fold/modular/factor.md)。两域均紧含于 $D_{4r}$，证 (1)。

## 从高阶导数恢复实局域性

设 $Z$ 是 Hilbert 空间值的实线性测试分布，定义在实时间的 $\mathbb R^{1+2}$。假设对某个整数 $k\ge1$，任一平移后的 $Q$ 与实 $f\in C_c^\infty(Q)$ 有
\[
         (\partial^\gamma Z)(f)\in V(\mathcal A(Q))
                             \qquad (|\gamma|=k).
\]
只需这里的轴向菱形。在任意固定实紧支光滑窗 $\psi$ 上，假定
\[
   \left\|Z\big(R^{-3}\psi((\,\cdot-b)/R)\big)\right\|\to0
       \quad(R\to\infty), \qquad \text{一致于平移 }b .
\]
则对所有 $r>0$ 有
\[
       \boxed{\quad
         Z(f)\in V(\mathcal M(D_{4r}))
                       \qquad (f\in C_c^\infty(Q_r)\text{ 实}).\quad} \tag{2}
\]

确实先取 $B=B^*$ 为有限多个 $D\Subset O_r$ 的局域代数的代数生成元的有限和与乘积所成。令 $K$ 为相应有限个闭菱形之并。在与 $K$ 每一点严格类空的开集内，可取小菱形 $Q$ 与 $K$ 仍类空。由局域性及假设，在该开集上一切 $k$ 阶导数均消失于实分布
\[
                    F_B=\operatorname{Im}\langle B\Omega,Z\rangle .
\]
故每个连通分支上 $F_B$ 都是次数小于 $k$ 的多项式。包含 $Q_r$ 的分支包含整条零时正射线，因为各零时底盘闭包同 $S_r$ 和射线分离。由于 $K$ 紧，该分支还含所有充分大 $R$ 时的 $R\,U$，$U$ 是以 $(0,e_1)$ 为心的一固定小开球。若该分支上的多项式不恒零，取其最高次齐次部分在 $U$ 上积分非零的一枚实测试，按 $R$ 放宽且除 $R^3$ 后的配对不趋零，矛盾。因此 $F_B$ 在 $Q_r$ 消失。对 $B$ 作自伴强逼近，用 (1) 得 (2)。这里使用的是**任意有限多个**盘的联合代数，逐个单盘的实向量正交不足以作最后一步。

## 低阶消失

若另有 $Z$ 中心化且翻号偶，对任一固定实紧支光滑 $\psi$，
\[
       \|Z(\psi_{s,b})\|
                     \le C_{\psi,L}s^{-1}
                        \qquad(0<s\le1,\ b\in L), \qquad
       \psi_{s,b}=s^{-3}\psi((\,\cdot-b)/s),
\]
其中 $L$ 为任意紧集，则 $Z=0$。确实 (2) 也可将原点移至 $b$，因为 $\mathcal A$ 的局域性与切口代数关系可按时空平移搬运。在中心 $b$ 处取实光滑概率窗逼近点。用平移协变的局域网及 [08 屏蔽 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)，时间能量记为 $D$。固定 $h>0$，得到
\[
        \|e^{-hD} Z(\psi_{s,b})\|
            \le C_{\psi,h}\,s^{p'}\|Z(\psi_{s,b})\|
                     \longrightarrow0,\qquad p'>1 .
\]
可在 $b$ 上乘任一紧支光滑测试再积分，令 $s\downarrow0$，由 $e^{-hD}$ 单射得断言。同理可把 $s^{-1}$ 换成 $s^{-d}$，其中 $d<p'$。

这一结论处理全部同阶导数已实局域的情形。只知波算子 $\Box Z$ 实局域时，多项式论证不适用。
