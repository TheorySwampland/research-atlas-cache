# 一份格上的两窗异号量与尺度弦差的局部反号

固定[题定模型](../../../problem.md)，令 $N_R(f)=E|M_{1/R}(f)|$。在[三尺度弦差](chord.md)的检验中，能否不先选择那个全局方向？加入同一份样本上两窗异号时较小的磁化，即可允许每一窗、每一条轨道的方向分别选择。还可以只检验两次相邻位置的弦差符号是否一致，倍率可预先定得任意近一。

## 同心窗的真实比较

取 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，$D_Qp(x)=Q^{-3}p(x/Q)$。考虑三种原格正读数
$$
 \begin{aligned}
 A_f(R)&=N_R(f),\\
 H_{Q,c}(R)&=N_R(p+cD_Qp),\\
 B_{Q,c}(R)&=N_R(p)+cN_{QR}(p)-H_{Q,c}(R)\\
 &=2E\big[\min(|U|,c|V|)\mathbf1_{UV<0}\big],\qquad
 U=M_{1/R}(p),\ V=M_{1/(QR)}(p).
 \end{aligned}                                                     \tag{1}
$$
$f$ 可取[高斯稿](curvature-gaussian.md#只问一条轴上的瞬时斜率)的任意有限正对角高斯混合。因此 $H$ 实际上已含在 $A$ 族内。$Q$ 只需取趋于无穷的任一预定序列的充分大项，$c$ 只需正有理数。

**原格估计**　存在 $k>0,Q_0<\infty$，使所有 $R\ge1,Q\ge Q_0,c>0$ 都有
$$
 \begin{aligned}
 \max(N_R(p),cN_{QR}(p))&\le H_{Q,c}(R)\le 2\max(N_R(p),cN_{QR}(p)),\\
 k\min(N_R(p),cN_{QR}(p))&\le B_{Q,c}(R)\le\min(N_R(p),cN_{QR}(p)).
 \end{aligned}                                                     \tag{2}
$$
而且取 $a=N_R(p),d=N_{QR}(p)$、$m=\min(a,cd)$、$M=\max(a,cd)$，
$$
 0\le 1-\frac{B_{Q,c}(R)}{m}
 \le C\left[
 (1+\log Q)^{-1/2} + R^{-3/4} + (1+\log(M/m))^{-1/2}
 \right].                                                         \tag{3}
$$
(2) 对共同放大的两窗不要求两者之间的磁化比远离一。(3) 说明当两份宽度及两份绝对磁化本身都高度分离时，异号量恢复较小的那一个，误差与哪一份较小无关。

**证明**　上界及 $H$ 的下界用[保序与三角不等式](absolute.md#格点输入与紧性)。由[高斯格窗的同心估计](curvature-gaussian.md#高斯混合绝对矩的完备性)，$X=U/a,Z=V/d$ 满足 $0\le E XZ\le C Q^{-1/2}$。二者各有绝对矩一和一致四阶矩上界。由翻号对称性和 Paley–Zygmund，$X>1/2$ 及 $Z<-1/2$ 的概率各至少为正常数。用从 $1/4$ 到 $1/2$ 线性升到一的截断函数 $g$，由[定量 FKG (6)](absolute.md#由-fkg-得到独立性)，
$$
 E g(X)g(-Z)\ge E g(X)\,E g(-Z)-16 E XZ\ge c_0-C Q^{-1/2}.
$$
在该乘积非零处，异号且两个绝对值均大于 $1/4$，取大 $Q_0$ 即得 (2)。

为证 (3)，交换记号后设 $B_{Q,c}(R)/m=1+w-E|X+wZ|$，$w=M/m\ge1$，两份读数均按各自绝对矩作单位。写 $e=Q^{-1/2}$。若 $w\le e^{-1/2}$，由[去相关绝对值界 (8)](curvature-mirror.md#同心两窗的定量分离)，$E|X+wZ|$ 与独立 $Z'$ 版本误差至多 $C\sqrt{we}\le Ce^{1/4}$。独立时 $B/m$ 即 $E\min(|X|,w|Z'|)$。它与一相差至多
$$
 E[|X|\mathbf1_{|X|>\sqrt w}]+E[|X|\mathbf1_{|Z'|\le w^{-1/2}}].
$$
用二阶矩及[高斯窗小值估计 (1)](curvature-small.md)，即得所需界。这里 (1) 可用一阶绝对矩单位，因其与 $q$ 一致可比。

若 $w>e^{-1/2}$，令 $\eta=e^{1/4}$，$s_\eta(z)=\max(-1,\min(1,z/\eta))$。有
$$
 \big||X+wZ|-w|Z|-X s_\eta(Z)\big|
 \le 2|X|\left(\mathbf1_{|Z|\le\eta}+\mathbf1_{|X|>w\eta}\right).
$$
右边的期望由 Cauchy、(1) 的小值上盖及 $w\eta\ge e^{-1/4}$ 控制。左边扣除项 $|EXs_\eta(Z)|\le Ce/\eta$。这就证明了 (3)。

## 不预定方向的局部反号判据

任取 $1<r<s$，$\theta=\log r/\log s$ 无理。令
$$
 \mathcal D z(t)=(1-\theta)z(t)+\theta z(t+\log s)-z(t+\log r).
$$
对 (1) 中每一个读数 $F$ 取 $z_F(t)=\log F(e^{\max(0,t)})$，左半轴截断仅为方便卷积。固定 $\sigma>0$，令 $\varphi_\sigma$ 为实轴上标准差 $\sigma$ 的中心高斯密度，置
$$
 C_F(t)=\mathcal D z_F(t),\qquad \widetilde C_F=\varphi_\sigma*C_F .
$$
再任取 $b_1,b_2>1$，使 $\log b_1/\log b_2$ 无理。例如 $2^{1/m},3^{1/m}$，$m$ 可事先定得任意大。

**定理**　以下命题等价。

* 每一条场切线各自有全倍率尺度律，允许指数依赖切线。
* 对每个读数 $F$，其弦差满足 $\liminf_{t\to\infty} C_F(t)\ge0$ 或 $\limsup_{t\to\infty} C_F(t)\le0$，方向可随 $F$ 变化。
* 对每个读数 $F$ 和每个固定实 $h$，有 $\liminf_{t\to\infty} C_F(t)C_F(t+h)\ge0$。
* 对每个读数 $F$，只需两个预定的移动量，有
$$
 \boxed{\qquad
 \liminf_{t\to\infty}\widetilde C_F(t)\widetilde C_F(t+\log b_j)\ge0
 \qquad (j=1,2).\qquad}                                          \tag{4}
$$

因而只要存在一枚非固定场，便有同一张固定表、同一个预定移动量和同一列热宽，使两次平滑弦差以固定正余量取相反符号。最后一项无需选择方向，但用了固定的对数尺度平滑。不可把其中的两个平滑因子分开在两列独立尺度上取极限。

### 向场切线传递

沿任意 $t_n\to\infty$ 抽场切线 $T$。在整条平移轨道上，把 $F$ 用同样公式替换成 $T(D_{e^t}f)$ 及相同两窗的读数，取对数记成 $Z_F(t)$。有
$$
 z_F(t_n+t)-z_F(t_n)\longrightarrow Z_F(t)-Z_F(0).
$$
确实，固定窗的绝对矩可按[紧性及一致可积](absolute.md#格点输入与紧性)传递，$B$ 的减法由 (2) 保证正下界。任意两个 $Z_F,Z_{F'}$ 之差有界，界可依赖两张固定表，**与轨道位置无关**。这是因为所有固定正高斯混合与同尺度的 $p$ 一致可比，固定倍率的比亦有上下界，再用 (2)。$z_F$ 在全轴上 Lipschitz，常数可依赖固定表。用 $D_{e^h}f-f$ 的 Schwartz 半范数界、铺盒、绝对值的 Lipschitz 性及 (2) 的正下界即可。因此 $C_F(t_n+t)$ 一致有界并逐点收敛到 $\mathcal D Z_F(t)$，平滑式也按同一高斯卷积传递。

若第一项成立，则 $Z_F$ 都是同一斜率的仿射函数，故每一种弦差都趋零。第二项蕴含第三项，且直接蕴含第四项。第三项保证每个 $\mathcal D Z_F$ 在全轴取一种弱符号，允许符号依赖于该切线。对第四项，令 $G_F=\varphi_\sigma*\mathcal D Z_F$。因 $\mathcal D Z_F$ 有界，$G_F$ 为实轴上整函数的限制。由 (4) 得 $G_F(t)G_F(t+\log b_j)\ge0$ 对所有 $t$ 成立。若 $G_F$ 不恒为零，避开它的离散零点集关于 $\mathbb Z\log b_1+\mathbb Z\log b_2$ 的可数个平移，任取其余一点。沿该点的稠密加法轨道，$G_F$ 均非零且同号，所以在全轴取一种弱符号。

### 同一轨道上两端的斜率

在第三项下令 $W_F=Z_F$，第四项下令 $W_F=\varphi_\sigma*Z_F$。于是每张表的 $\mathcal D W_F$ 都定号。照[三角核](chord.md#沿整条伸缩轨道)取 $a=\log r,d=\log s$，
$$
 k(u)=\begin{cases}(1-\theta)u&0\le u\le a,\\
                    \theta(d-u)&a\le u\le d,\\0&\text{其余},\end{cases}
 \quad K=\int k,\qquad
 Y_F(t)=K^{-1}\int k(u)W_F(t+u)\,du .
$$
则 $K Y_F''=\mathcal D W_F$，故每个 $Y_F$ 或凸或凹。$Y_F-Z_F$ 有界，因为 $Z_F$ 是 Lipschitz 函数。因此 $Y_F'$ 在负、正无穷处有两个有限极限 $d_-,d_+$，对所有表都是同一对数，因为任意两表之差有界。若 $d_-<d_+$，本轨道上所有 $Y_F$ 都只能凸。若 $d_->d_+$，则都只能凹。

取基窗 $p$，记 $Z_p=Z_{A_p}$。固定大数 $L$。选 $u$ 远向负端、$v$ 远向正端，使 $Q=e^{v-u}$ 落在允许的序列上，并使
$$
 |Z_p(u+t)-Z_p(u)-d_-t|+|Z_p(v+t)-Z_p(v)-d_+t|\le C
 \qquad (|t|\le2L).                                               \tag{5}
$$
可先从该序列取充分大 $Q$ 再置 $u=-\tfrac12\log Q,v=-u$。由 $Y_p'$ 两端收敛，选到斜率误差各小于 $1/L$，再用 $Y_p-Z_p$ 有界，故 $C$ 与 $L$ 无关。取正有理 $c$ 使 $|\log c+Z_p(v)-Z_p(u)|\le1$。

将 $Z_{H_{Q,c}}(u+t)$ 与 $Z_{B_{Q,c}}(u+t)$ 都减去 $Z_p(u)$，由 (2)、(5)，在 $|t|\le2L$ 上分别等于
$$
 \max(d_-t,d_+t)+O(1),\qquad \min(d_-t,d_+t)+O(1).                 \tag{6}
$$
这里 (2) 的常数对所有 $Q,c$ 一致至关重要。还须说明对 $B$、$H$ 所作卷积不引入依赖 $Q$ 的误差。事实上在全轴上，由 (2) 两份对数读数分别与
$$
 \max(Z_p(u+t),\log c+Z_p(v+t)),\qquad
 \min(Z_p(u+t),\log c+Z_p(v+t))
$$
只差一个一致常数。两个比较函数的 Lipschitz 常数均至多为 $Z_p$ 的常数。两次卷积核的一阶绝对矩有固定上界。因此 (6) 对应的 $Y$ 在 $-L,0,L$ 三点仍有同一量级 $O(1)$ 的误差。

若 $d_->d_+$，则最大值那一行在 $\pm L$ 的和比中心两倍高 $(d_--d_+)L+O(1)$，矛盾于凹性。若 $d_-<d_+$，则最小值那一行同理矛盾于凸性。故两端斜率相等，每个 $Y_F$ 仿射。特别在第四项，$\varphi_\sigma*\mathcal D Z_F=0$，由高斯 Fourier 变换处处不为零，可对紧支光滑频率测试相除，得 $\mathcal D Z_F=0$。第三项也有同样结论。

由[二项移位去卷积](chord.md#去掉卷积)，$Z_F(t)-d_-t$ 有界且满足零弦差，故是常数。对每个 $b>0$，$T$ 与 $f\mapsto b^{-d_-}T(D_b f)$ 在全部正高斯混合上有相同的绝对一阶矩。它们均是实际子列场的正倍数，故[高斯完备性](curvature-gaussian.md#高斯混合绝对矩的完备性)给出同律。这完成等价性。

## 边界

(2) 将两次反向尾事件的概率一致下盖到真实原格上，消除了预先选定弦差方向的要求。(3) 还给出任何幅度比下靠较小一边的误差。仍未证明 (4) 的两次弦差不会在实际尺度上反号。即使这一局部问题解决，切线各自固定之后还有[跨轨道慢漂移](obstruction.md)的问题。
