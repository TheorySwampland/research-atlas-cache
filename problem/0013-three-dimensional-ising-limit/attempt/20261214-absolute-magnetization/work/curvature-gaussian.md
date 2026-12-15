# 单份高斯窗的每轴严格比较

[镜面稿](curvature-mirror.md)利用稳定核取得普通三点差的正下界。这里对**真正的高斯窗**得到逐个轴的双侧严格斜率界，以及全部逆宽参数上的联合曲率下界。模型仍为[题定自由态](../../../problem.md)。

## 正高斯混合

定义未经归一的格点磁和及其凸泛函
$$
 S=\sum_{j=1}^k c_j\sum_{x\in\mathbb Z^3} e^{-s_j\cdot x^2}\sigma_x,
 \qquad
 \Phi(\log c,s)=\log E|S|,\qquad x^2=(x_1^2,x_2^2,x_3^2).
$$
取 $c_j>0$，$p_j=c_j/\sum c_l$。给定 $0<a_-<a_+<\infty$，以下在 $a_-\le R^2s_{ji}\le a_+$、$R$ 充分大时一致成立，常数只依赖 $a_-,a_+$ 和模型。$k$ 任意。

**逐轴斜率**　$\Phi$ 连续可微。写 $m_j=\partial_{\log c_j}\Phi$，则
$$
 \sum_j m_j=1,\qquad m_j\asymp p_j,\qquad
 \boxed{\quad \epsilon m_j\le -s_{ji}\partial_{s_{ji}}\Phi
                   \le (1/2-\epsilon)m_j\quad}                     \tag{1}
$$
对每个 $j$ 和每个轴 $i$ 有同一 $\epsilon>0$。特别，固定任意同心混合中各项的连续积分质量，在第 $j$ 个高斯窗改变一条轴的宽度 $r_{ji}=s_{ji}^{-1/2}$，即将其权系数同时乘以 $r_{ji}^{-1}$（常数因子固定），所得对数绝对磁化沿 $\log r_{ji}$ 的负斜率在 $[2\epsilon m_j,(1-2\epsilon)m_j]$ 中。这里连续积分质量与格点总权在宽窗时相差指数小的相对误差。每种坐标伸缩的比较都严格，既排除不衰减也排除按一维体积倒数衰减。

**联合曲率**　沿仿射路径 $\log c_j\mapsto\log c_j+\tau b_j$、$s_j\mapsto s_j+\tau v_j/R^2$，分布意义下
$$
 \frac{d^2\Phi}{d\tau^2}\ge c\left[
  \sum_j p_j|v_j|^2 + \sum_j p_j\left(b_j-\sum_l p_l b_l\right)^2
 \right] .                                                        \tag{2}
$$
右边在路径当前点取值。唯有所有宽度固定、只共同乘相同标量时允许曲率退化。

## 原格响应在中心小盒的下界

用 $q(R)=\|M_{1/R}(p)\|_2$，$p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，及[滑动红外比较 (5)](curvature-stable.md#稳定半群与可用输入)。由齐次性先取 $\sum c_j=1$。记 $w_x=\sum_jc_j e^{-s_j\cdot x^2}$、$k(x)=E[\sigma_x\operatorname{sgn}S]$。[镜面比较 (3)](curvature-mirror.md#镜面比较) 给 $k\ge0$ 且逐坐标偶、关于每轴绝对值非增。正乘积高斯上下包络给 $E|S|\asymp R^3 q(R)$。

有 $\eta,c_0>0$ 使
$$
 \inf_{\|x\|_\infty\le\eta R}k(x)\ge c_0 q(R).                     \tag{3}
$$
证明如下。对任意点 $x$ 都有 $\sum_y w_y G(x-y)\le C\chi_R$。确实，可先取 $x=0$，因为原协方差与窗均逐坐标对称递减，卷积在零点最大，再用各倍径环的滑动上界和高斯尾。因此对任意格点集 $D$，有
$$
 0\le R^{-3}\sum_{x\in D}w_x k(x)
 \le R^{-3}\left\|\sum_{x\in D}w_x\sigma_x\right\|_2
 \le C q(R)\left(R^{-3}\sum_{x\in D}w_x\right)^{1/2}.
$$
在三条窄层 $|x_i|<\eta R$ 的并上，末括号至多 $C(\eta+1/R)$。故取足够小 $\eta$，在该并以外仍有正常数比例的响应质量。至少有一点 $k(x)\ge c_0 q(R)$，由坐标序传给整个小盒。

## 远柱衰减与严格的半维上盖

固定 $j$ 及第一轴，令
$$
 h(n)=R^{-2}\sum_{y,z} e^{-s_{j2} y^2-s_{j3} z^2} k(n,y,z).
$$
$h$ 偶且非增，$h(\lfloor\eta R\rfloor)\gtrsim q(R)$。另有对 $D\ge2$ 的上盖
$$
 h(\lceil D R\rceil)\le C q(R)\sqrt{\frac{\log(2D)}D}.             \tag{4}
$$
把左侧上盖为 $|n|\le\lceil D R\rceil$ 上的平均。该平均由相应的归一长柱磁和二范数控制。沿长轴切成 $O(D)$ 段长至多 $R$ 的格柱，各段用 $R^{-3}$ 单位，二范数至多 $Cq(R)$。相隔 $l\ge2$ 个整段的两份读数协方差至多 $C q(R)^2/l$，由[镜面稿 (4)](curvature-mirror.md#镜面比较)、滑动红外界及格权绝对和有界。这给出平方平均的 $C q(R)^2\log(2D)/D$ 上盖。此处可用 $\lfloor R\rfloor$ 作整段长度，截短只在柱端。

写 $s=s_{j1}$，设
$$
 T_s(l)=R^{-1}\sum_{|n|\le l}(1/2-sn^2)e^{-sn^2}.
$$
所有 $T_s(l)$ 非负。因为逐圈加项只从正转负，而 Poisson 求和给
$$
 T_s(\infty)=R^{-1}(1/2+s\partial_s)
       \left(\sqrt{\pi/s}\sum_{k\in\mathbb Z}e^{-\pi^2k^2/s}\right)\ge0.
$$
取 $D$ 固定大到 (4) 使 $h(\lfloor\eta R\rfloor)-h(\lceil D R\rceil)\ge c q(R)$。对两界之间的整数 $l$，黎曼和一致给
$$
 T_s(l)=(l/R)e^{-s l^2}+O_D(1/R)\ge c_{D,\eta}>0.
$$
由 Abel 求和，
$$
 R^{-1}\sum_n (1/2-sn^2)e^{-sn^2}h(n)
 \ge \sum_{l=\lfloor\eta R\rfloor}^{\lceil D R\rceil-1}
       T_s(l)[h(l)-h(l+1)]\ge c q(R).                            \tag{5}
$$

## 强凸性的证明

在每个正高斯混合上 $S$ 无原子。条件于偶子格，奇子格自旋独立且两个符号的条件概率都不小于同一 $p_0>0$，因为邻接度固定且临界温度有限。每个奇站可用概率 $2p_0$ 独立抽一枚公平符号。条件于任意 $m$ 个奇站之外的值、抽取指示以及未抽取的值。若其中抽中 $k$ 个，正系数和取得某一指定值对应一个反链。沿均匀随机排列生成的极大链至多命中一次，故该值条件概率至多 $2^{-k}\binom{k}{\lfloor k/2\rfloor}$。令 $m\to\infty$ 即得断言。这也给 $\Phi$ 的连续可微性，因格和及其导数在每个参数紧集上绝对收敛，而符号只在零值不连续。

定义概率
$$
 \pi(j,x)=\frac{c_j e^{-s_j\cdot x^2} k(x)}{E|S|}.
$$
于是 $m_j=\sum_x\pi(j,x)$，$-s_{ji}\partial_{s_{ji}}\Phi=\sum_x\pi(j,x)s_{ji}x_i^2$。由 (3)，$\pi(j,x)\ge c p_j/R^3$ 于中央小盒。故 $m_j\gtrsim p_j$ 且上式右边 $\gtrsim p_j$。$m_j\lesssim p_j$ 直接由单窗二范数得出。(5) 给 $m_j/2-\sum_x\pi(j,x)s_{ji}x_i^2\gtrsim p_j$，这就证明了 (1)。

沿 (2) 的仿射参数路，任一当前点以 $S_0$ 为其磁和。在该点之后或之前移动 $h$ 时，支撑直线给
$$
 \Phi(\tau+h)-\Phi(\tau)
 \ge\log\frac{E[S_{\tau+h}\operatorname{sgn} S_0]}{E|S_0|}
 =\log E_\pi e^{h(b_j-v_j\cdot x^2/R^2)} .
$$
对正负 $h$ 相加，以 $h^2$ 除，得右端的方差下界。对非负紧支光滑 $\tau$ 测试积分可用 Fatou，因为右端两个对数之和非负。

由中央小盒的 $\pi$ 下界，上述方差至少为 $c$ 乘在 $j\sim p$ 与独立均匀小盒格点上的方差。后者为
$$
 \sigma_R^2\sum_jp_j|v_j|^2+
 \operatorname{Var}_{j\sim p}\left(b_j-\mu_R\sum_i v_{ji}\right),
$$
其中 $\mu_R,\sigma_R^2$ 是小盒均匀坐标平方除以 $R^2$ 的均值与方差。均值有界，方差有正下界。由平方和不等式，这便下盖 (2) 的右端。


## 只问一条轴上的瞬时斜率

令 $\mathcal G$ 为所有有限正混合
$$
 f(u)=\sum_{j=1}^k c_j e^{-a_j\cdot u^2},\qquad c_j>0,\quad a_j\in(0,\infty)^3,
$$
用 $s_j=R^{-2}a_j$ 计算上面的 $\Phi$。给每张表选第一项和第一条轴，记
$$
 D_R(f)=-s_{11}\partial_{s_{11}}\Phi.
$$
这是一个单独的、严格正的无量纲读数。可以把窗内格点和成分按 $\pi$ 取样，读 $\mathbf1_{j=1}a_{11}x_1^2/R^2$ 的平均。则
$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
   \lim_{R\to\infty}D_R(f)\text{ 对每张 }\mathcal G\text{ 表存在}.\quad} \tag{6}
$$
全体表指不同拆分也可分别输入。只用正有理系数及正有理参数也足够。

### 高斯混合绝对矩的完备性

先说明只需 $A_{1/R}(f)/A_{1/R}(g)$ 对 $f,g\in\mathcal G$ 收敛，其中 $A_a(f)=E|M_a(f)|$。直接用[同心分离 (7)–(8a)](curvature-mirror.md#同心两窗的定量分离)。对宽窗 $S=M_{1/R}(f)$ 和窄窗 $U=M_{1/(\delta R)}(g)$，$0<\delta\le1$，$\delta R\ge1$，有
$$
 0\le E[SU]\le C_{f,g}q(R)^2,
 \qquad \frac{E[SU]}{E|S|\,E|U|}\le C_{f,g}\sqrt\delta .
$$
第一式只需每个固定 $x$ 都有 $E[S\sigma_x]\le C_f q(R)^2$，这是 (3) 证明中用的行和界，窄窗格权总和一致有界。第二式用滑动红外及正窗可比。于是 (8a) 的误差以 $C_{f,g}\sqrt\delta$ 为参数趋零。窄窗在宽格距下仍是一枚正高斯窗，和窗仍在 $\mathcal G$。故先固定 $\delta$ 令 $R\to\infty$，再令 $\delta\to0$，由[相对偶矩的恢复 (11)–(12)](curvature-mirror.md#从绝对磁化比得到相对偶矩) 得任意两条子列场的高斯混合偶矩只差依赖阶数的正倍数。逐坐标偶紧支窗直接用 $u_i=e^{-x_i^2}$ 的多项式逼近即可，不需从属积分反演。最后用[远距镜像](curvature-mirror.md#用远距镜像去掉未知因子) 定倍数和全场。这个论证也说明，绝对矩比只需测 $a_j\in[1,2]^3$ 的正混合，再允许加一枚 $a=4^l(1,1,1)$ 的同心窄窗。此时从 $[1,2]^3$ 扩到全部正参数，在极化后的**矩**上作解析延拓即可。

### 由瞬时斜率拼回全部绝对矩

设 $f(u)=c e^{-a\cdot u^2}+g(u)$，$g\in\mathcal G$。记 $f_b$ 为把 $a_1$ 乘 $b\ge1$ 后的窗。给定 $T>1$ 有
$$
 \log\frac{A_{1/R}(f)}{A_{1/R}(f_T)}
 =\int_1^T D_R(f_b)\,\frac{db}{b}.                                 \tag{7}
$$
由 (1)，积分在 (6) 右侧条件下有极限。另一方面 $e^{-Ta_1(x_1/R)^2}$ 把第一项限到窄层。与 (3) 证明中的窄层估计一样，用 $f_T\le f$ 给出一致行和上盖，格权总和至多 $C_f R^3(T^{-1/2}+R^{-1})$ 对第一项成立，故
$$
 0\le\log\frac{A_{1/R}(f_T)}{A_{1/R}(g)}
      \le C_{f,g}(T^{-1/2}+R^{-1})^{1/2}.
$$
因此任意正混合加一项时的绝对矩比有极限。比较 $f+g$ 与 $f,g$ 分别逐项添加即可还原任意两张表的绝对矩比，充分性得证。

### 由 C 返回梯度

对任一场切线 $X$ 及 $f\in\mathcal G$，$X(f)$ 在零点无原子。有一个不需密度估计的证明。首先 $\Pr(X=0)=0$。用任一紧支非负非零窗 $p$，正方差给 $\Pr(X(p)=0)<1$。把 $k$ 个平移送到互相远离的位置，由[远区 FKG](curvature-mirror.md#用远距镜像去掉未知因子) 及闭集弱收敛上界，$\Pr(X=0)\le\Pr(X(p)=0)^k$。再对每个非零温和分布 $T$，$x\mapsto T(f(\cdot-x))$ 是实解析函数，因为复平移在 Schwartz 空间局部全纯。它不恒为零，因为 $\widehat f$ 处处严格正，若 $\widehat f\,\widehat T=0$，在任意紧支光滑测试上可局部相除。实解析函数的零集为零测集，故由场平移不变和 Fubini 得所求。也可参见[有限格小值上盖](curvature-small.md)。

若 C 成立，则对任一固定正窗单位下的全格距极限 $X$，
$$
 D_R(f)\longrightarrow
 \frac{E[X(c_1 a_{11}u_1^2 e^{-a_1\cdot u^2})\operatorname{sgn}X(f)]}
      {E|X(f)|}.
$$
无原子性处理符号，二阶矩上盖处理一致可积。对任一子列场也成立相同公式，且对该场右端随正参数连续。因此若 (6) 仅在正有理参数表上成立，则所有子列场对应的斜率函数在稠密集相等，进而处处相等。由紧性得 (6) 右侧的完整结论。

## 仍缺的符号

(1) 实际控制了每次比较中的单项符号。写 $a=(a_{ji})$，$v_f(t)=\Phi(\log c,t a)$，取 $t=R^{-2}$。由 (1)、(2)，
$$
 0<c_f\le -t v_f'(t)\le3/2-c_f,
 \qquad v_f''(dt)\ge c_f\,dt/t^2.
$$
两窗差 $u=v_f-v_g$ 有界，$tu'$ 也有界，故
$$
 \sup_{0<s<r<1}\left|\int_s^r t\,u''(dt)\right|<\infty.
$$
上限 $1$ 可由紧段连续可微及凸性处理。若对每两窗能证该积分在 $s\downarrow0$ 时收敛，则 $su'(s)-u(s)$ 有极限，积分 $(u(s)/s)'$ 即得 $u(s)$ 有极限，因而有 C。反之 C 给 $u(s)$ 收敛，且 $sv_f'(s)$ 由凸性及固定倍径割线趋于 $-(3-\Delta)/2$，$g$ 同理。故这个带号积分的收敛也与 C 等价。现得到了严格的单项正曲率和任意尺度段的有界带号积分，尚未证两项的差在全尾收敛。
