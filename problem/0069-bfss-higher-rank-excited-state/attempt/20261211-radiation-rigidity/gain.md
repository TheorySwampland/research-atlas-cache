# 平方可积性在外端给出额外指数

[入口](ATTEMPT.md) · Lacia · atlas-69

本节开始去掉[固定振动态](family.md)的限制。先取该文相同的三组普通角型，容许前两行的差有界。假设
$$
H_h u_h=z_h u_h,\qquad \|u_h\|=1,\qquad z_h\longrightarrow E_p,
\quad h=j/(n-d/2),\quad L=h^{-2/3},\quad H_h=H_3/L .
$$
令 $\mathcal S$ 为[单次穿越](monotone.md)的最短作用量，$\varphi$ 为相应的从全部井出发、在 $\mathcal S$ 截顶的距离。记 $O_\epsilon(e^{(\epsilon-a)/h})$ 对每个 $\epsilon>0$ 成立为指数率至少 $a$。结论为

1. 在每个正定正规形状紧片，$e^{\varphi/h}u_h$ 有亚指数界，即对每个 $\epsilon>0$ 是 $O_\epsilon(e^{\epsilon/h})$。
2. 有固定 $A<\infty,\delta>0$，在 $|X|>A L$ 上有
    $$
    \boxed{\quad \|u_h\|_{|X|>AL}\le C e^{-(\mathcal S+\delta)/h}.\quad}
    \tag{1}
    $$
    这里 $X$ 取物理单位。$\delta$ 与 $z_h-E_p$ 的趋零速度无关。

## 先取得作用量本身

在[内墙与指数转移](barrier.md)中，将 $B h$ 换成充分小的固定 $b>0$，截取 $H_{\rm in}\le E_p+b/3$，平滑正部支撑再扩至 $2b$ 以内。取 $z_h<E_p+b/6$。用
$$
\Phi_b=\int_0^\varphi
 \left(1-\frac{C b}{\min(t,(\mathcal S-t)^{2/3})}\right)_+dt .
$$
在 $b$ 固定后 $h\to0$，同一能量式在井以外给足够的正差，井中 $\varphi\le C'b$ 允许 $e^{C'b/h}$ 损失。全局相位差至多为 $C b\log(2/b)$。墙的支撑仍满足 $\varphi\ge\mathcal S-C b^{3/2}$。内列的秩上界不变，Gram 截断和残源估计给
$\|V\|\le C_b h^{-M} \exp(-(\mathcal S-C b\log(2/b))/h)$。
[紧支撑观测转移](uniform.md)所需反证只涉及 $z_h\to E_p$ 的序列，紧支撑质量集中仍由[连通图传播](family.md)得到，此处内谱补还留有固定间隙。因此在这列真实能量上有同样的 $C_b/h$ 补逆估计。恢复真场再令 $b$ 任意小，便得第一条，以及某固定 $A_0$ 下
$$
\|\langle |X|/L\rangle^{-3/2}u_h\|_{|X|>A_0L}
 \lesssim_\epsilon e^{-(\mathcal S-\epsilon)/h}.
\tag{2}
$$
$A_0$ 可固定，因为[截顶距离外端](monotone.md)和内列支撑不需随 $b$ 扩大。

## 物理二分外端

从现在起算子用原单位，能量 $\mathcal E=L z_h\asymp L$。取 $a$ 固定大于 $A_0$ 的充分大倍数。$r=|y|$ 是二分外半径。在 $|X|\gtrsim a L$ 的三单体角区，全部物理场的局部形式至少为 $\mathcal E+c |X|$，因第三行大于四，标量快真空不可能出现。说明精度。固定小锥外所有根间距有固定比例的正下界，任一给定大 $R$ 环带，把法变量用频率 $R$ 归一。比较于精确冻结的各根振子，法动能与法势只需损失一个任意小固定比例，费米主项不变且余项 $o(R)$。这是[实际图](chart.md)的法宽和零阶估计，也可先限法宽为固定常数，法宽外势为 $cR^2$。因此保留正的 $cR$ 间隙，取 $a$ 大可扣掉 $\mathcal E$。远离对易形状及二分侧界也有同一余量。二分区的实际快补有 $\ge\mathcal E+cR$，直接用[补估计 (4)–(5)](shift.md)保留 $H_{\rm B,2}\ge0$，此处 $R\gg\mathcal E$，不需要第三行趋大。所有截断保持普通类型。

取平滑一次正半径 $q\asymp |X|$，在深二分图和其侧截断区恰为 $r$。可在单位球上将各分离管的外半径以不变分片接到总半径，保证 $|\nabla^m q|\lesssim_m |X|^{1-m}$。定义
$$
\phi(q)=\alpha n(1-4a L/q),\qquad 0<\alpha\ll1 .
$$
只在 $q\gtrsim aL$ 使用。$q$ 在各片一致可比，$|\nabla\phi|\lesssim\alpha n/q\lesssim \alpha\sqrt R$，$|\nabla^2\phi|\lesssim\alpha n/R^2$。设 $N_R$ 为 $e^\phi u_h$ 在稍大物理环带的范数，环带以 $q$ 或 $|X|$ 计。取
$$
\mathcal N^2=\sum_{R\gtrsim aL}N_R^2,\qquad
\mathcal B=\|u_h\|_{c aL<|X|<C aL}.
$$
这里求和只扩张固定次缓冲，所有起始壳均在 (2) 的外端，$c,C$ 固定。对每个固定 $h$，权在无穷远有界，$\mathcal N$ 有限。以下不把快速增长的权移出壳。

对上述有间隙的例外区作加权 IMS。$|\nabla\phi|^2$ 由间隙吸收，每嵌套一层常数或比例宽截断都至少得到 $R^{-1}$ 的平方质量因子。故除深二分外的 $e^\phi u_h$ 及其固定二阶内图为 $O_{D}(R^{-D})N_R$，任意固定 $D$；用更大的缓冲覆盖壳。二分上取同一个真空 $J$，$f=J^*u_h$，在上述侧界切断零延拓。令 $K=H_2-\Delta_y/2$。则在外端内部有
$$
\begin{aligned}
\|e^\phi(u_h-Jf)\|_R&\lesssim R^{-3/2}N_R,\\
\|e^\phi(K-\mathcal E)f\|_R&\lesssim R^{-2} N_R .
\end{aligned}
\tag{3}
$$
关键是把权施在**原补方程**上。先对 $e^\phi u_h$ 用局部 IMS 及[平方图 (8)](shift.md)，实际未加权微分的一、二阶在加权范数下花 $\sqrt R,R$，含 $\kappa$ 权。梯度产生的 $|\nabla\phi|$、$|\nabla\phi|^2$ 及 $\Delta\phi$ 都在预算内。令 $g=u_h-J f$，则
$Q_f(H_3-\mathcal E)g=-Q_f(H_3J-JK)f$
在缓冲内成立，快门和侧门误差任意次小。快门取在 $J$ 的整个法支撑上一致为一，导数位于有隙例外区。以 $e^{2\phi}$ 乘缓冲截断平方测试，因为 $q=r$，全部这些权与 $Q_f$ 对易。补间隙吸收 $|\nabla\phi|^2$，右侧的列大小由[式 (9)](shift.md)至多 $C R^{-1/2}N_R$，缓冲梯度每次花 $R^{-1}$。故 $g$ 在权下为 $O(R^{-3/2}N_R)$，梯度和 $\kappa$ 项为 $O(R^{-1}N_R)$。用粗二阶界及[式 (10)–(11)](shift.md)取真实真空行，得 (3)。未将 $(K-\mathcal E)$ 与快速权的交换子计入原强源。

再在 $r\le2aL$ 截去 $f$，$r\ge3aL$ 恢复，仍写作 $f$。该截断的导数支撑及未完全恢复的区域上 $\phi\le0$。设 $e=(K-\mathcal E)f$，则
$$
\|r^2 e^\phi e\|\le C(\mathcal N+n\mathcal B),\qquad
\mathcal N\le C(\|e^\phi f\|+\mathcal B)+o(1)\mathcal N .
\tag{4}
$$
第一式的起始截断导数花 $O(L^{-1}\sqrt L)$，乘 $L^2$ 后正好为 $O(n)$。第二式使用 (3) 和低于截断的有限壳，起始缓冲可按 $q\le4aL$ 划分使其上 $\phi\le0$。

## 大幂径向恒等式

慢场按外球谐 $\ell$ 投影。$\ell< n/3$ 时子第二行至少为 $n-d-\ell-O(1)$，用[低球谐检验](window.md)与[两角 (4)](angular.md)，子第一行也至少如此，故 $H_2-\mathcal E\ge c L^2$。带权测试，$|\phi'|^2=O(L)$ 可吸收。于是这部分满足
$$
\|e^\phi f_<\|\lesssim L^{-4}\|r^2 e^\phi e\|.
$$
对其余球谐把径向测度平展到 $dr$，即取 $F=r^4 f_\ell$。完整子算子外的径向部分是
$-\partial_r^2/2+\Lambda_\ell/(2r^2)$，
$\Lambda_\ell=(\ell+3)(\ell+4)$。取 $b=r^3 e^{2\phi}$ 和对称径向乘子 $A_b$，由精确一维配方，
$$
\begin{aligned}
\langle F,i[K,A_b]F\rangle
 ={}&\int b'\left|F'+\frac{b''}{2b'} F\right|^2\\
 &+\int\left[
  \Lambda_\ell b/r^3+\tfrac14\big(b'''-(b'')^2/b'\big)\right]|F|^2 .
\end{aligned}
\tag{5}
$$
此处内积还包括完整子空间。令 $\mu=r b'/b=3+8\alpha n a L/r$。因 $\mu\ge3$ 且前两阶 Euler 导数均为 $O(\mu)$，有
$$
|b''/b'|\lesssim\mu/r,\qquad
|b'''-(b'')^2/b'|=|b'(\log b')''|
 \lesssim \mu^2 b/r^3 .
$$
若分开取两项绝对值会多损失一个 $\mu$。固定 $\alpha$ 小且 $n$ 充分大时，(5) 第二行至少为 $c n^2\|e^\phi F\|^2$。写两行的和为 $\mathcal D_\ell$。则
$$
\|r^{-2}e^{-\phi} A_b F\|
 \lesssim \|r e^\phi F'\|+\|\mu e^\phi F\|
 \lesssim\mathcal D_\ell^{1/2}.
$$
由原强源测试并按球谐平方求和，得
$$
n\|e^\phi f_\ge\|\lesssim\|r^2 e^\phi e\|.
$$
对固定标签先做有限半径截断再取极限。$\phi$ 此时有界，$b=O_n(r^3)$，因[临界尾界](tail.md)及慢方程的局部能量式，$\int r^2|\partial_r f|^2$ 有限。外截断交换子由同一二次矩的壳尾控制。亦可先截有限球谐再求和。

将此式和低球谐界代入 (4)，大 $n$ 可吸收 $C\mathcal N/n$，得 $\mathcal N\lesssim\mathcal B$。当 $q>8aL$ 时 $\phi\ge\alpha n/2$，由 (2) 在固定起始壳取充分小 $\epsilon$，便得 (1)。半径 $A$ 可再增加固定倍数。该论证不依赖子谱到 $\mathcal E$ 的距离，也不需要在二分外端预先排除闭通道。
