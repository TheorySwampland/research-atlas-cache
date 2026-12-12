# 与二次速率对易的记录指标只能是常数

采用[参考窗正则性 (1)](regular.md)，另用 t15g [小片负矩](../../20261211-ising-c4-03-even-channel/mass.md)。记 $B=D^*cD$，$c(y)=1+|y|^2$，$\Gamma(u,v)=\int c Du Dv\,dM$。令 $\chi$ 为面记录的指示函数。设

$$
      E[\chi\Gamma(Bu,v)]=E[\chi\Gamma(u,Bv)]
                         \quad(u,v\in\operatorname{Dom} B^{3/2}). \tag{1}
$$

则 $\chi$ 几乎处处为常数。本页条件需要 $\chi$ 对标记位置无依赖。各乘积公式取物理时间型的普通链式法则再按位置加权，见[严格隙稿末段](strict.md)。

## 对易乘子

在中心化空间按 $E\chi\Gamma(u,v)=\langle B^{1/2}u,P B^{1/2}v\rangle$ 定义 $0\le P\le I$，常数上取零。谱隙保证 $B^{-1/2}$ 在中心化空间有界。式 (1) 给 $P$ 与 $B$ 强对易。确实以 $B^{-1/2}$ 作用于两份算子域测试即可得弱对易，故 $P$ 保持算子域且与预解式对易。置 $K=PB$，$L=(I-P)B$，取联合谱定义域。两者为强对易的非负自伴算子，和为 $B$。两者的热半群都是 Markov 的。以 $K$ 为例，$K+\epsilon B$ 在 $B$ 的型域上是权 $\chi+\epsilon$ 的积分，因变量截断不增能量而保 Markov 性，且常数在零空间。按联合谱送 $\epsilon\downarrow0$ 即可。$L$ 同理。

$P$ 对 $2\le p<4$ 的 $L^p$ 有界。列出证明以便使用在小量高矩上。给定 $s>0$ 和整数 $n$，做一个平稳链，从 $\pi_X$ 出发，交替以 $e^{-sK},e^{-sL}$ 转移，共 $n$ 轮。可在可数面窗给出的标准概率空间上实现，单次转移以 $\int a(x)T b(x)\,d\pi_X$ 定义两时联合律并取条件概率即可。给终点读数 $f$，取随链揭示的条件期望鞅，只累加每轮第一步的鞅差，再条件回终点，所得算子记为 $P_{s,n}$。二次范数至多一，四次范数有绝对上盖。后者可直接用四阶鞅平方函数等价。具体若鞅为 $M$、差为 $d_j$，由
$$
        M_n^2=M_0^2+2\sum M_{j-1}d_j+\sum d_j^2
$$
以及 $\|\sum M_{j-1}d_j\|_2\le\|\max |M_j|\|_4\|(\sum d_j^2)^{1/2}\|_4$ 与 Doob 不等式，解二次不等式得
$\|M_n\|_4\asymp\|M_0\|_4+\|(\sum d_j^2)^{1/2}\|_4$。只保留部分差时平方函数不增。插值即给各个上述指数的一致界。

与任一终点 $g$ 配对，因鞅差正交，所得正是每轮第一步的两份差配对之和。给定当前记录后的剩余转移为 $e^{-sL} e^{-j sB}$，$j$ 由零至 $n-1$。故

$$
        P_{s,n}=\sum_{j=0}^{n-1}e^{-2js B}e^{-2sL}(1-e^{-2s K}).
$$

先送 $n\to\infty$ 再送 $s\downarrow0$，谱乘子有界且趋于 $K/B$，常数上为零。二次强极限及 Fatou 给 $P$ 的 $L^p$ 界。

## 恢复指标

取[参考窗正则稿](regular.md)的 $h,Z=\Gamma(h,h)$。于是 $K h=P B h$ 与 $B h$ 均属某个 $L^{2+\epsilon}$。若 $v$ 有界且 $v\in\operatorname{Dom}B$，则 $h v$ 与 $h^2$ 在型域。以下对 $hv$ 只作弱配对，无须预设 $\Gamma(h,v)$ 二次可积。

对这样的 $v$，在有界型域测试 $z$ 上用分部及乘积法则有

$$
 \begin{aligned}
    E\Gamma(hv,z)&=E[z\, (hBv+vBh-2\Gamma(h,v))],\\
    E\chi\Gamma(hv,z)&=E[z\, (hKv+vKh-2\chi\Gamma(h,v))].
 \end{aligned}                                                     \tag{2}
$$

右侧括号均在 $L^q$，某个 $q<2$ 可任意接近二，因为 $|\Gamma(h,v)|\le Z^{1/2}\Gamma(v,v)^{1/2}$。因此上述公式仍可用 $e^{-\delta B}Kh,e^{-\delta B}Bh$ 作测试。确实它们在型域和 $L^{2+\epsilon}$ 内，以实截断在这两种范数中同时逼近即可。按 (1) 的强对易，第一式左边以 $e^{-\delta B}Kh$ 测试等于第二式左边以 $e^{-\delta B}Bh$ 测试。送 $\delta\downarrow0$，热半群在每个有限 $L^p$ 强连续，得

$$
 E[h(Kh\,Bv-Bh\,Kv)]=2E[(Kh-\chi Bh)\Gamma(h,v)].
$$

对 $h^2$，由 $Z\in L^2$ 得 $B(h^2)=2hBh-2 Z$，$K(h^2)=2hKh-2\chi Z$。于是 $\langle K h^2,Bv\rangle=\langle B h^2,Kv\rangle$ 给

$$
       E[\chi Z\, Bv]=E[Z\,Kv]+2E[(Kh-\chi Bh)\Gamma(h,v)] .
$$

第一项由 $Z$ 在型域及 $P$ 在型域的收缩性控制，第二项用 $(Kh-\chi Bh)\sqrt Z\in L^2$。故绝对值至多 $C\|B^{1/2}v\|$。有界算子域测试为算子核，用预解式作用于有界二次稠密集即可。因而 $\chi Z\in\operatorname{Dom}B^{1/2}$。

最后 $Z$ 有所有有限负矩，取一枚固定小片的 $M$ 质量即可上盖其倒数。由梯度在等值集上的局部性，

$$
          D(\chi Z)=\chi D Z .
$$

确实在 $\chi=0$ 上用 $\chi Z=0$，在 $\chi=1$ 上用 $\chi Z-Z=0$。等值集局部性本身可对一个实型域变量 $u$ 用趋零的光滑函数、导数有界且逐点趋于 $\mathbf1_{\{0\}}$ 的截断和闭性得到。为把结论传给 $\chi$，需要控制 $D Z$ 与逆幂的乘积。由[正则稿 (2)](regular.md)的证明，$\int c|D Z|^2 dM$ 在面概率下有某个 $1+\sigma$ 次矩。具体每个二幂档的平方积分有任意固定阶的粗多项式矩，由 $c_H$ 多项式上盖及 $M(P)$ 高矩。与严格可和的一次幂次界插值，取 $\sigma>0$ 充分小，仍有严格可和的幂次，最后按各档平方根求和。故 $\int c|DZ|^2dM/Z^2$ 可积。取 $(\chi Z)/(Z+\delta)$ 作有界型域函数，梯度为 $\delta\chi D Z/(Z+\delta)^2$。可在 $0\le \chi Z\le Z$ 的锥内使用固定 $\delta$ 的 Lipschitz 复合并作截断。送 $\delta\downarrow0$，由支配及闭性得 $D\chi=0$。$A$ 的常数核即给结论。
