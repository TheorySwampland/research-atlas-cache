# 真长度幂的共同磁投影与角向维数

ising-max-10，Lacia。取一份 02 [磁权 (1)](../../20261211-ising-c4-02-entropy/weight.md)，维数 $d=1/2+\delta$，$0<\delta<1/4$，$\nu=1-\delta$。沿用增广网、其实际切线和以下稿件各自的候选前提。02 [长度乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md) 为 f3da9cc9fd3a，03 [角铅笔 (2)–(3)](../../20261211-ising-c4-03-even-channel/support/parabola.md) 为 97c6d86fd92b。另取 t16w [正长度](../../20261211-conformal-locality/midpoint/exclude.md)、[无零点 (1)](../../20261211-conformal-locality/midpoint/multiplier.md)、[跨实轴 (2)](../../20261211-conformal-locality/midpoint/lower.md)，分别为 186bbba2c5f5、9680acfe90bc、45df5fe508e7。版本用 Git blob。未另作全链复核。

## 共同磁子空间

在磁权直积分的内部空间上，记 $J$ 为共同的单磁等距，$\mathcal P=JJ^*$，$\Lambda$ 为真长度。把参考长度和真长度都酉化为对数坐标 $x$ 的 $dx$ 测度。按 $e^{-itx}$ 的 Fourier 约定，$\operatorname{ran}J$ 为
$$
            \widehat v(t)=m(t)g(t),\qquad g\in L^2(\mathbb R).
$$
$m$ 是上半平面全纯向量收缩，实边范数一。角向 Hilbert 空间记 $\mathcal N$，设
$$
             n=\dim \overline{\operatorname{span}}\{m(z):\Im z>0\}.
$$
则 $n=1$ 当且仅当支撑上每条切线都按 $d$ 尺度固定。若 $n>1$，则任给 $\alpha>0$，
$$
       \boxed{\quad v\in\operatorname{ran}J\cap\operatorname{Dom}\Lambda^\alpha,
            \quad (1-\mathcal P)\Lambda^\alpha v=0
                          \quad\Longrightarrow\quad v=0 .\quad}       \tag{1}
$$
这个投影不允许共同质量函数在每个纤维上另选。未从单份磁权支撑推到全部切线。

精确地说，取任意正整数 $k$、任给 $\alpha>0$，置
$$
       W_k(t)=\left\|\bigwedge_{j=0}^{k-1}m(t+ij\alpha)\right\|^2.
$$
则
$$
 \boxed{\quad k\le n\quad\Longleftrightarrow\quad
       \int_{\mathbb R}\frac{-\log W_k(t)}{1+t^2}\,dt<\infty .\quad}   \tag{2}
$$
此时 $W_k$ 至多在实轴离散集上为零。若 $k>n$ 则恒零。特别在 t16w [全质量谱 (1)–(2)](../../20261211-conformal-locality/light/mellin.md)（b9cfb580a1fb）第二个差中，取 $\alpha=2$ 有
$$
             T(t)-|F(t+i)|^2=|B(t+i)|^2 W_2(t).
$$
故在支撑未固定时这个差除离散集外严格正，无需整锥模期望有限。

## 证明

先设某个外积全纯恒零，取最小的次数 $k$，必有 $k\ge2$。在上半平面选 $z_0$，使其每个 $z_0+i\ell\alpha$ 处前 $k-1$ 列均独立，$\ell=0,1,\ldots$。这是避开可数个离散集。由相继两组的重叠及 $k$ 列相关，每组 $k-1$ 列张成同一空间 $V$。任意消去 $V$ 的连续线性泛函作用于 $m(z)$ 得有界解析函数，零列包含上述等差列，故恒为零。确实用 Cayley 映射到圆盘后，该列到单位圆的距离之和发散，与非零有界解析函数的 Jensen 公式矛盾。从而 $n=k-1$。若外积不恒零，取一个非零标量分量，同一 Jensen 公式在非零点作中心，按 Fatou 引理传到边界，得到 (2)。各列全纯跨实轴，故边界零点离散。

$n=1$ 时写 $m(z)=h(z)e$，$\|e\|=1$。$h$ 在上半平面无零点且跨实轴，$-\log|h|$ 非负调和且在实轴为零，所以等于 $\tau\Im z$。例如映到圆盘后，对同心圆用 Poisson 公式并抽取有限正测度弱极限，连续的零边值迫使测度仅在无穷远的像有质量。故 $h(z)=h(0)e^{i\tau z}$。在 03 的式 (3)
$$
       (A+2(z+i)C+(z+i)^2 I)m(z)
               =((z+i)^2+\nu^2)m(z+2i)                               \tag{3}
$$
中与 $e$ 配对，比较二次项得 $1=e^{-2\tau}$。因而 $D=0$，03 的式 (2) 给支撑的尺度固定。反向逐条用[双向长度交织](../../20261211-conformal-locality/light/fixed.md#双向长度交织)。双向长度交织使参考与真长度的任意谱乘法相容，换到对数坐标后等距既为乘法又与平移对易，因而是常列。

最后，若 $v$ 如 (1)，则 $a(t+is)=\widehat{e^{sx}v}(t)$ 在 $0<s<\alpha$ 是 $L^2$ 条带全纯函数，闭带连续取 $L^2$ 边值。其与 $m(t+is)$ 的外积亦然，底边为零，故整带为零。这个唯一性也可将外积在 $t$ 再作 Fourier 变换，局部频带上解一阶常系数方程。顶边同时在 $m(t)$ 和 $m(t+i\alpha)$ 的直线上。由 (2) 两线几乎处处相交于零，得 $\Lambda^\alpha v=0$。正长度性给出 (1)。这里未倒推 $g$ 的逆变换有指数矩。

## 有限维时的第二份计数

若 $n<\infty$，则
$$
  \boxed{\quad K_*<\infty,\qquad
                  \#\operatorname{supp}\rho\le n .\quad}             \tag{4}
$$
$\rho$ 是 02 [整锥剩余谱律 (2)](../../20261211-ising-c4-02-entropy/loss/residual.md)（7a7214ba0358），沿用同一增广网。由 (3) 的型域结论，有限维空间 $V$ 全含于 $\mathcal V_A$，其上 $A$ 型有界。03 [和式 (1)](../../20261211-ising-c4-03-even-channel/support/strip.md)（845df4ae110a）中的 $h$ 为一，角能量积分有限，得第一项。02 [Gram 核 (1)](../../20261211-ising-c4-02-entropy/loss/kernel.md)（72d809b1244c）给
$$
 \lim_{N\to\infty}\langle m(Nz),m(Nw)\rangle
                =\int\overline{z^{ia}} w^{ia}\,d\rho(a).
$$
一切有限子矩阵秩至多 $n$。取 $z=i e^s$，便是测度 $e^{-\pi a}\rho(da)$ 中全部字符的 Gram 核。若有 $n+1$ 个不同支撑点，取足够小的 $h>0$ 使其在 $a\mapsto e^{iha}$ 下仍互异，$s=0,h,\ldots,nh$ 的 Vandermonde 矩阵可逆，矛盾。

(4) 没有排除两个相反的非零频率。仅凭等距、单向传播及 (3)，需警惕[两分量模型](../dispatch/supply.md)中允许的径向联络。该模型没有验证实际网的全部输入。
