# 不预设位置矩的形状下界

沿用[旋转恒等式](rotation.md) 的记号。这一估计在原始图闭包上处理任意正能原子，不要求选定的本征值低于子块阈值。它同时给出有限半径下界和精确区分超多重态极化的检验。

## 带权定理

设 $w$ 为有界正实规范不变光滑标量，$r^2w$ 有界，并且
\[
 r|\nabla w|\le 2w,\qquad |\nabla w|\le q w/32. \tag{1}
\]
则对 $d=18+c$，
\[
 E\langle w\alpha\rangle_W
 \ge\frac{\sqrt d}{60}\langle w\rangle_W. \tag{2}
\]
不要求 $w$ 是径向函数。特别可取 $w=(L^2+r^2)^{-1}$，$qL\ge32$。更一般地，若非负光滑的 $s(x)$ 是规范不变量，$r|\nabla s|\le s$，$|\nabla s|\le1$，且 $s$ 在无穷远处至少线性增长，则 $(L^2+s^2)^{-1}$ 同样可用。

为免去无界算符的歧义，把 $\rho(x)=\tau(W(x)^*W(x))$ 看成在配置空间的概率密度，定义
\[
 \rho_J(x)=\sum_{i<j}\tau((W(x)J_{ij})^*W(x)J_{ij}),\qquad
 m=\int w\rho,\qquad m_J=\int w\rho_J .
\]
[旋转公式 (6)](rotation.md) 对这里的权重仍成立。先乘半径 $R$ 的标准截断，额外第一导数乘 $B$ 的大小为 $O(w)$，乘 $F$ 的大小为 $O(wr^2/R)$，均在外壳，积分后趋零。保留项用 (1) 和 $r^2 w$ 的有界性控制。

## 旋转的加权平方

令 $Z=\sum_{i<j}R_{ij}T_{ij}$，则 $\|Z\|\le\sqrt{18c}$，$\sum J_{ij}^2=dI+2Z$。这用到了两族算符彼此对易，及各族的 Casimir。$Z$ 属右侧 Clifford 二级，故 $\sum_{\beta=1}^{16}\Gamma_\beta Z\Gamma_\beta=12Z$。取 $H_w=[w]_W$，
\[
 4\tau(ZH_w)=\sum_\beta\tau(Z\Gamma_\beta[\Gamma_\beta,H_w]),\qquad
 [\Gamma_\beta,H_w]=q^{-1}[[Q_\beta,w]]_W.
\]
对任意固定矩阵 $M$ 和纤维乘子 $B(x)$，
$|\tau(MW(x)^*B(x)W(x))|\le\|M\|\|B(x)\|\rho(x)$。
由 $[Q_\beta,w]=-i C_\beta(\nabla w)$ 及其范数 $|\nabla w|/\sqrt2$，
\[
 |m_J-dm|\le\frac{8\sqrt{18c}}{32\sqrt2}m
 \le\frac{2\sqrt2}{32}dm,\qquad m_J\ge0.91dm. \tag{3}
\]
这一步保留了任意大的额外旋转类型。

## 微分误差

每个平面取 $a_i=a_j=1$，其它 $a_l=-2/7$。以 $P=(i,j)$ 记平面，$F_P,B_{P,\beta},a_P$ 取[公式 (5)](rotation.md) 中相应对象。以 $J_P$ 乘 (6) 并对 $\mathcal K$ 取归一化迹，最后求和。主项为 $m_J$。对一个平面，左边的导数项在每点的纤维范数至多
\[
 \frac{|\nabla w|}{2}|a_Px|.
\]
这是因为 $\gamma^{ij}$ 正交，所以每行线性组合 $B_{P,\beta}$ 的平方仍为 $|a_Px|^2/2$。对每个坐标方向，36 个平面中有 8 个包含它。因而 $\sum_P|a_Px|^2=(8+28\cdot4/49)r^2=72r^2/7$。总误差用迹 Cauchy 不等式逐点后再积分得
\[
 \int\sqrt{18/7}\,r|\nabla w|\sqrt{\rho\rho_J}
 \le 2\sqrt{18/7}\sqrt{m m_J}.
\]
用 (3) 及 $d\ge18$，左边迹总和的实部至少为
\[
 m_J-2\sqrt{18/7}\sqrt{m m_J}\ \ge\ (9/50)dm . \tag{4}
\]

## 形状项

由无迹条件
\[
 F_P=\frac97(A_{ii}+A_{jj}),\qquad
 |F|_{\ell^2}^2=\frac{81}7\sum_i A_{ii}^2\le\frac{81}7\alpha^2.
\]
用 $D_P^*J_P=-K_P-R_PT_P$，其中 $K_P=R_P^2-I/2$。因为 $R_P^2\le4I$，
$\sum K_P^2\le 3\sum R_P^2+9I=63I$。
故在每个配置
\[
 \left\|\sum_P F_P(K_P+R_PT_P)\right\|
 \le(\sqrt{63}+2\sqrt c)|F|_{\ell^2}.
\]
第二项使用了 $\|R_P\|\le2$ 和 $\sum\|T_Pv\|^2=c\|v\|^2$。这控制了 (6) 右边的第一项。

右边的导数误差先将 $\sum_\delta\gamma^{ij}_{\beta\delta}[Q_\delta,w]$ 合并为一个范数 $|\nabla w|/\sqrt2$ 的乘子。每个平面的两个迹项均可以 $\|J_P\|\le2+\sqrt c$ 控制，16 个 $\beta$ 与反对易的两项抵消分母 32。再用 $\sum_P|F_P|\le6|F|_{\ell^2}$。于是整个右边的绝对值至多为
\[
 \begin{aligned}
 E\frac9{\sqrt7}\left(\sqrt{63}+2\sqrt c+
 \frac{6(2+\sqrt c)}{32\sqrt2}\right)\langle w\alpha\rangle_W
 &\le 10 E\sqrt d\,\langle w\alpha\rangle_W .
 \end{aligned} \tag{5}
\]
最后一步用 $\sqrt{63}+2\sqrt c\le\sqrt{15/2}\sqrt d$ 及 $2+\sqrt c\le\sqrt{11/9}\sqrt d$。比较 (4) 与 (5) 得到 (2)。

## 可用范围

式 (2) 是对原本征空间平均的必要条件。它约束的标量 $\alpha/r^2$ 介于零与 $\sqrt{8/9}$，因此可直接用于归一化形状的概率估计。一般低能向量没有 (6) 的两次同能压缩，不能照搬此结论。另一方面，若在某秩只知道矩阵尺寸很大或相对非对易性很小，都没有给出 $w\alpha$ 的上界。给出该上界或另外控制本征态在外区的行为仍是独立的分析问题。
