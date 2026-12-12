# 径向外场的凹性与应力

Lacia，`ising-trace`。仍用[径向稿](radial.md)的原格输入和单位。这里允许场在检验尺度内大幅度地相对变化。

## 原格符号

令 $F:[0,\infty)\to[0,\infty)$ 非降且凹，有有限正的极限。将源 $h_z=\lambda F(|z|^2/R^2)$ 直接加进指数，$\lambda>0$。令 $B$ 为[无迹模板 (1)](unit.md)，$n=x/|x|$。有
$$
             n^{\mathsf T} E_h B(x)n\ge0 \quad(x\ne0).              \tag{1}
$$
该符号不取连续极限。只需两个定标常数正。可先在对每对镜适配的对称自由盒证明；若 $F$ 最终为常数，无限体积就是正均匀场的有限倾斜。一般 $F$ 可用截平增加到原场并比较自由态的局部自旋积期望。逐有限盒与逐场作两重上确界可交换，由 GKS。

沿用[逐站稿 (1) 的证明](radial.md)。过站 $x$ 的两个斜镜以 $(e_i+e_j)/\sqrt2,(e_i-e_j)/\sqrt2$ 作法线，键镜则以 $e_i,e_j$ 为法线，经过相邻单位方格中心 $c$。斜镜情形记 $c=x$。每个法线方向 $\nu_k$ 以 $c\cdot\nu_k\ge0$ 定正，零时任选。一个轨道的平方半径除以 $R^2$ 正好为
$$
                   d+\mu u+\nu v,\quad
          \mu,\nu=\pm1,\qquad u,v\ge0 .
$$
取相应闭象限代表。把该轨道的指数展开到 $Z_{ab}$，四个系数按正数倍分别是四值的平均、两个一阶差的平均及二阶混合差的**负值**。全部非负，最后一个用凹性。这些方向在所有轨道上一致。故仍可用幂级数正性。保持 $Z_{11}$ 取负双奇的约定。

斜镜上换正方向前 $P_i-P_j=-2\sigma_x Z_{11}$，换向后多出 $\operatorname{sgn}(x_i^2-x_j^2)$，零处不需考虑。于是
$$
          (x_i^2-x_j^2) E_h(P_i-P_j)(x)\le0 .
$$
键镜上换向前 $F_{ij}=-8 Z_{00}Z_{11}$。若 $x_ix_j\ne0$，换向后多出 $\operatorname{sgn}(x_i x_j)$，四片同号。故 $x_i x_j E_h\bar F_{ij}(x)\le0$。合并得 (1)。

## 去掉均匀背景

下取 $F$ 光滑、最终等于 $t>0$，$\lambda=a_R$，$f(r)=F(r^2)$。设 $m_h(x)=E_h\sigma_x$，$m(u)$ 是常源 $u$ 的磁化，$p(u)=\int_0^u m$。记
$$
          H_h(x)=E_h\Theta^\circ(x)+3 h_x m_h(x)-3p(h_x).
$$
任取[径向稿 (4)](radial.md)的 $\psi,\chi,w$，令 $r=|x|/R$。则
$$
 \boxed{\begin{aligned}
      &\sum_x \psi(r) H_h(x)
          +a_R\sum_x (m_h(x)-m(h_x))\chi(r)r f'(r)\\
      &\qquad = \sum_{x\ne0} w(r)n^{\mathsf T} E_h B(x)n
                                  +O(R^{-\epsilon}) \ \ge -C R^{-\epsilon}
 \end{aligned}}                                                     \tag{2}
$$
对某个 $\epsilon>0$。这里 $\Theta^\circ$ 是[固定原格迹](coefficient.md)。$F$ 可以在中心等于零。若用紧支、非负、非增的光滑 $\chi$，取 $\psi=\chi+r\chi'/3$，不要求 $\psi\ge0$，同式成立，且不必去远尾。

证明。先在 $L=R^\delta$ 处截断 $v(y)=\chi(|y|)y$，$\delta>0$ 充分小。按[实背景 (1)](background.md) 在单位大小片上求和，损失 $O(L^3)$ 倍误差；源及速度各固定阶导数一致有界，分片求和的导数项抵消。有
$$
     \sum_x Dv(x/R):\big(E_h T^\circ(x)+h_x m_h(x)I\big)
             =-a_R\sum_x m_h(x)v(x/R)\cdot\nabla f(x/R)
                                     +O(R^{-\epsilon}).
$$
这里暂以同一符号记截断速度和 $y\mapsto f(|y|)$。减去 $p(h_x)I$ 再分部，右边 $m_h(x)$ 换成 $m_h(x)-m(h_x)$。实际在积分中用 $P_R(s)=R^3p(a_R s)$、$P_R'(s)=m(a_Rs)/g_R$。$P_R$ 的局部一致 Lipschitz 及[实背景 (5)](background.md)给源在相邻格胞内的两项误差均为负幂；非常源部分支撑固定，常源部分的 Riemann 费用至多 $O(L^3/R)$。

只须去掉速度截断。远处比较 $E_h T^\circ(x)$ 和常源 $a_R t$ 的读数。在 $l\le |x|_\infty<2l$，$l\gtrsim LR$，把读数同截到半径 $\asymp l/32$，两者的误差由[外壳 (2)](shell.md)为 $O(l^{-3-\tau})$。截断部分以及磁化的差由[正场全表赔率](../20261211-tangent-uniqueness/entropy/mass.md)为多项式乘 $e^{-cl/R}$，因为变源仅是中心 $O(R)$ 盒的正密度变换。均匀场的剪切为零，标量扣除 $p$ 后由[实背景 (2)](background.md)逐站 $O(R^{-3-\epsilon_1})$。它只须在截断过渡带乘 $O(L^{-3})$ 求和，过渡带内侧 $\operatorname{div}v=3\psi$ 本来就紧支。故去截断有严格幂余量。代入 $Dv=\psi I-w(nn^{\mathsf T}-I/3)$，用 (1)，得 (2)。

(2) 的第二项含同尺度非均匀源引起的磁化偏差，不能把它删去，亦未证明首项单独的符号。即使零场分离迹消失，非零场接触和偏差仍可给右边的量。
