# 周期格柱上的单调响应与第二能级的统一分离

取临界最近邻格，横截面 $\Lambda$ 为两个边长在 $[n,An]$ 内的周期方向，纵向无限，零场。常数可依赖固定 $A$。用[传递谱](transfer.md)的 $T,u,\pi$ 和 Markov 矩阵
$$
             P(\xi,\zeta)=T(\xi,\zeta)u(\zeta)/u(\xi).
$$
记本征值 $1=\lambda_1>\lambda_2\ge\lambda_3\ge\cdots>0$。对端面图样 $\xi<\zeta$ 仅相差一个自旋的有序对 $e=(\xi,\zeta)$，写 $\Delta_e f=f(\zeta)-f(\xi)$。单调指对自旋坐标递增，允许常值。$P$ 保持单调性，由铁磁半柱的端层条件律和 FKG 得到。

**结论。** 在[主稿全尺度输入](../paper/statement.tex)及[有号外端的分歧臂比较](../fk/sector.md)下，有一固定整数 $a$、正权 $p_e$ 和单调锥上的正线性泛函 $B$，使对任一单调 $f$ 和任一 $e$，
$$
               c p_e B(f)\le \Delta_e P^{a n} f\le C p_e B(f).       \tag{1}
$$
$p_e$ 可随图样极小。$B$ 消去常数，对每个非常数单调函数严格正。由此 $\lambda_2$ 为单根，所属本征函数可取严格递增且翻号奇，横向平移不变。存在与格宽无关的常数 $c_0,C_0>0$ 使
$$
       c_0\le -n\log\lambda_2\le C_0,\qquad
                     n\log(\lambda_2/\lambda_3)\ge c_0.             \tag{2}
$$
这还给出很长的柱中全部单调响应向同一磁模态的**相对**指数逼近，见末节。

## 单站端面改变的传播

下文记 $g_n=\sqrt{q(n)}$，$v_n=n^3 g_n$，$\chi_n'=n^3 q(n)$。用 $Z_l$ 记第 $l$ 层图样，$\mu_\xi$ 表给定 $Z_0=\xi$ 时的未来律。对 $e=(\xi,\zeta)$，分别在 $\mu_\zeta,\mu_\xi$ 下独立取两份自旋 $\sigma,\tau$。用[分歧域着色](../box/sector.md)，$D$ 为两自旋相反的站，$E$ 为同号的站。给定分区，在两域取双倍耦合的 FK 实键。第零层仅翻转站 $x$ 属于 $D$，该站的第一份符号为正，余下第零层的 $E$ 符号已指定。所有不碰 $x$ 的 $D$ 实簇仍有独立公平符号。$x$ 所在实簇记为 $C_x$，定义
$$
                    p_e=\Pr(C_x\text{ 碰第 }n\text{ 层}).
$$
以下只需在有限长柱上做分歧簇操作。取未来纵向长度趋于无穷，局部自旋联合律收敛。碰第 $n$ 层只需读到该层，故 $p_e$ 有极限，且由沿纵向固定直线穿过的正概率知 $p_e>0$。

在上述耦合构造中，将第一份自旋仅在 $C_x$ 上翻号，所得自旋服从 $\mu_\xi$，因为其余 $D$ 簇的符号同时反转不改分布。故对第 $n$ 层及以后的整个记录有总变差上界 $p_e$。而且任意站 $i$ 的均值差等于 $2\Pr(i\in C_x)$。给任意固定 $D_0\ge 4$，
$$
 \begin{aligned}
 \|\mu_\zeta(Z_l\in\cdot)-\mu_\xi(Z_l\in\cdot)\|_{\rm TV}
              &\le p_e &&(l\ge n),\\
 c_{D_0}g_n p_e\le E_{\mu_\zeta}\sigma_i-E_{\mu_\xi}\sigma_i
              &\le C g_n p_e &&(2n\le i_{\rm long}\le D_0 n).
 \end{aligned}                                                       \tag{3}
$$
上界先在第 $n$ 层使用总变差，给定那一层后的目标站磁化绝对值至多 $C g_n$，由小比例完整盒的正负边界夹住。

核对下界。取边长与 $n$ 成小固定比例的内盒 $J=Q_s(z)$，要求一个充分大固定倍的缓冲仍在柱内且不绕过周期方向。按[有号外端比较](../fk/sector.md)中“触及局部平面方片”一节的逐点证明，记 $p_4=\Pr(C_x\cap Q_{4s}(z)\ne\varnothing)$，对每个 $i\in J$ 有
$$
                       c g_s p_4\le\Pr(i\in C_x)\le C g_s p_4 .      \tag{4}
$$
左式也可直接在[分区稿 (4)](../box/sector.md)前用有号稿 (2) 去掉已规定符号的外接 $E$ 簇。唯一指定的 $D$ 符号可先通过交换两副本随机化，连通事件不变。右式先读 $Q_{4s}(z)$ 的内边界和外部，$x$ 是否碰此内边界已定，$i$ 尚需一条走出半径 $s$ 小盒的 $D$ 臂。用同一有号稿的单臂上盖即得。此处全部内盒都可直接按原格处理。

用固定数目这样的盒覆盖第 $n$ 层，其中一盒的 $p_4$ 至少为 $c p_e$。再用固定数目的重叠盒沿第 $n$ 至第 $D_0 n$ 层内的格路传递 (4)，得 (3) 的下界。这里周期横截面使任一目标站都有完整缓冲。对于有限多个小格宽可调整常数，由统一有限能量沿固定长度路径得到正下界。

由 (3) 和[端面密度界 (1)](transfer.md)，第 $2n$ 层及以后的记录相对于平稳柱的边际满足
$$
 \left\|\frac{d(\mu_\zeta-\mu_\xi)}{d\mu}\right\|_\infty\le C p_e,
 \qquad
 \left\|\frac{d\mu_\xi}{d\mu}-1\right\|_\infty\le C e^{-c k}
          \quad\text{对第 }k n\text{ 层及以后},\ k\ge2.               \tag{5}
$$
第一式先在第 $n$ 层读总变差，再传 $n$ 步。第二式用 $P^n$ 对 $\pi$ 的一致正下界缩小总变差，再以末 $n$ 步的密度上盖恢复逐项界。给定目标层，之后的条件核共同，故估计对整个后缀成立。

## 用有序差分读所有单调函数

在平稳柱上令
$$
          M_l=\frac1{|\Lambda|g_n}\sum_{i_{\rm long}=l}\sigma_i,\qquad
          B(f)=\operatorname{Cov}_\mu(f(Z_0), M_{3n}).
$$
对固定单调 $f$，存在非负系数 $a_e$，使任意层函数 $h$ 满足
$$
                     \operatorname{Cov}_\pi(f,h)=\sum_e a_e\Delta_e h.
                                                                        \tag{6}
$$
确实，选择 $b$ 使 $b+f>0$。按 $b+f$ 倾斜后的 $\pi$ 随机支配 $\pi$，由 FKG。取一份单调耦合，在每对有序图样之间沿单点增加的路径望远镜求和，再乘回 $\pi(b+f)$ 即得 (6)。特别由 (3)，
$$
 \begin{aligned}
          B(f)&\asymp\sum_e a_e p_e,\\
 \operatorname{Cov}_\mu(f(Z_0),\sigma_i)
         &\asymp_{D_0} g_n B(f)
                  \qquad(2n\le i_{\rm long}\le D_0 n).
 \end{aligned}                                                       \tag{7}
$$
只要 $f$ 非常数，就有 $B(f)>0$，因为 (6) 在 $h=f$ 时非零。

令 $F=P^{2n}(f-\pi f)$，则 $F$ 单调且
$$
                            \|F\|_\infty\le C B(f).                  \tag{8}
$$
对固定目标图样 $\omega$，$F(\omega)=\operatorname{Cov}_\pi(f,R_{2n}(\cdot,\omega))$，用到了可逆性。第 $2n$ 层的密度差由 (5) 上盖为 $C p_e$。代入 (6) 即得 (8)。此处先平滑 $f$，所以即使 $f$ 是极罕见事件的指标，后面也不需除以该事件的概率。

## 中间的微弱观测

以下归一化 $B(f)=1$。选大固定整数 $k$，令 $U$ 为第 $kn$ 至第 $(k+1)n-1$ 层整个厚带，$Y=F(Z_{(k+2)n})$。由 (7)、平稳性和 Markov 性，在平稳柱上
$$
     \operatorname{Cov}_\mu\left(Y,v_n^{-1}\sum_{i\in U}\sigma_i\right)
                            \ge c_1>0 .
$$
这里的原函数 $f$ 与所测站的间距在 $3n$ 至 $4n$ 内，$c_1$ 与 $k$ 无关。厚带归一和的二矩一致有界，由[外图局部上盖](extension.md)和行和估计。对带内较远的两站也有 $G_{\rm cyl}(i,j)\le C q(n)$，可先在它们周围的两枚分离完整小盒外给定所有自旋，盒内条件独立且各自均值至多为 $C g_n$。结合 (5)、(8)，固定 $k$ 足够大，使对每个 $\xi$ 有
$$
                   \sum_{i\in U}\operatorname{Cov}_{\mu_\xi}(Y,\sigma_i)
                                   \ge c_1 v_n/2 .                  \tag{9}
$$
各单项非负，由 FKG。以下 (3) 中取 $D_0=k+2$，其下界常数可依赖已选的 $k$。

令 $\tau>0$ 为小常数，$\theta=\sqrt{\tau/\chi_n'}$。对每个 $i\in U$ 给出独立的二元报告 $z_i$，条件概率为
$$
                 \Pr(z_i=\pm1\mid\sigma)=(1\pm\theta\sigma_i)/2 .
$$
给定同一份报告后，两份先验在 $U$ 上只增加相同的实场 $\operatorname{arctanh}(\theta)z_i$。因此有序端点 $\xi<\zeta$ 仍给出有序的 $Y$ 后验均值。写 $\gamma$ 为独立公平报告的参考律，
$$
 \begin{aligned}
 L_\xi(z)&=E_{\mu_\xi}\prod_{i\in U}(1+\theta z_i\sigma_i),\\
 H_\xi(z)&=E_{\mu_\xi}(Y-E_{\mu_\xi}Y)\prod_{i\in U}(1+\theta z_i\sigma_i),
 \qquad D(z)=L_\zeta(z)-L_\xi(z).
 \end{aligned}
$$
$L_\xi$ 是报告密度，且 $\|H_\xi/L_\xi\|_\infty\le 2\|F\|_\infty$。由刚才的后验比较，
$$
              E_{\mu_\zeta}Y-E_{\mu_\xi}Y
                   \ge E_\gamma\left[\frac{H_\xi}{L_\xi}D\right].    \tag{10}
$$
确实，先在 $\mu_\zeta$ 的报告边际下把后验均值降到 $\mu_\xi$ 的后验均值，再减去 $\mu_\xi$ 的原均值。报告差对常数积分为零。

下面验证带着 $p_e$ 的统一小剂量展开。若 $\nu$ 为 $U$ 自旋上的任一有号测度，密度对平稳边际绝对值至多为 $b$，置 $L_\nu(z)=\int\prod_i(1+\theta z_i\sigma_i)\,d\nu$。其 $j$ 阶 Walsh 部分 $L_\nu^{(j)}$ 满足
$$
                  \|L_\nu^{(j)}\|_{L^4(\gamma)}
                           \le b(C\sqrt\tau)^j .                     \tag{11}
$$
先看二次范数。令 $\sigma,\sigma'$ 为独立平稳样本，$W=\sum_{i\in U}\sigma_i\sigma'_i$。展开所有有序 $j$ 元组，重复元组也只贡献矩的平方，得到
$$
  \|L_\nu^{(j)}\|_2^2
     \le\frac{\theta^{2j}}{j!}\int W^j d\nu\,d\nu
     \le\frac{\theta^{2j} b^2}{j!}(E W^{2j})^{1/2}.
$$
平稳柱零场满足 Wick 上界。$E W^{2j}$ 是各 $2j$ 点矩平方之和，对 Wick 配对和用 Cauchy，得
$$
       E W^{2j}\le ((2j-1)!!)^2
             \left(\sum_{i,l\in U}G_{\rm cyl}(i,l)^2\right)^j
                      \le ((2j-1)!!)^2(C{\chi_n'}^2)^j .
$$
末式在近区用全尺度平方泡界及外图误差，在远区用 (9) 之前的分离小盒上盖。由 $(2j-1)!!/j!\le2^j$，得到所需二次范数界。四次范数至多再乘 $3^{j/2}$。这一初等 Walsh 估计可按变量数归纳，把多项式写成 $A+z_i B$，用 $\|A+z_iB\|_4^2\le\|A\|_4^2+3\|B\|_4^2$ 即可。故有 (11)。

由 (5)、(8)，三份有号测度 $L_\xi-1,H_\xi,D$ 使用的密度上界分别为 $C,C,Cp_e$，且常数阶都为零。对 $L_\xi-1$，这里的常数一可单独扣除，仅对正阶使用 $\mu_\xi$ 的密度界。因而三份四次范数依次至多为 $C\sqrt\tau,C\sqrt\tau,Cp_e\sqrt\tau$。在 $L_\xi\ge1/2$ 处用 $2|H_\xi|$，余处用后验均值一致上盖和 $\|L_\xi-1\|_2$，得 $\|H_\xi/L_\xi\|_2\le C\sqrt\tau$。由 Hölder，
$$
 \left|E_\gamma\frac{H_\xi}{L_\xi}D-E_\gamma H_\xi D\right|
                 \le \|H_\xi/L_\xi\|_2\|1-L_\xi\|_4\|D\|_4
                 \le C p_e\tau^{3/2}.
$$
不同阶正交，(11) 还将 $E_\gamma H_\xi D$ 中二阶及以上的贡献上盖为 $C p_e\tau^2$。一次项恰为
$$
 \frac{\tau}{\chi_n'}\sum_{i\in U}
     \operatorname{Cov}_{\mu_\xi}(Y,\sigma_i)
             \left(E_{\mu_\zeta}\sigma_i-E_{\mu_\xi}\sigma_i\right)
                 \ge c_k\tau p_e
$$
由 (3)、(9) 及 $g_n v_n=\chi_n'$。取足够小的固定 $\tau>0$，(10) 给
$$
            \Delta_e P^{(k+4)n}f\ge c p_e .
$$
上界由 (8) 与 (3) 首行直接得到。恢复 $B(f)$ 即证 (1)，$a=k+4$。这个证明只用局部分歧臂比较，无需先证明任何跨越簇薄尾或极限场的条件独立。

## 统一谱隙

在模常数的单调函数锥上取 $K=P^{an}$。先说明 $\lambda_2$ 有非零单调本征函数 $\phi$。有限格上单调函数线性张成全部函数，例如所有主上集指标已足够。故某个中心化单调函数在 $\lambda_2$ 空间中投影非零。以 $P^l/\lambda_2^l$ 作用并令 $l\to\infty$，得到这样的 $\phi$，归一 $B(\phi)=1$。由 (1)，$\phi$ 严格递增。

对任一单调 $h$，(1) 及其对 $\phi$ 的上界给
$$
       K h-\delta B(h)K\phi\quad\text{单调},\qquad
                         \delta=c/C>0 .
$$
任取与 $\phi$、常数都正交的实本征函数 $g$，其本征值为 $\lambda$。置
$$
         m=\min_e\frac{\Delta_e g}{\Delta_e\phi},\qquad
         M=\max_e\frac{\Delta_e g}{\Delta_e\phi}.
$$
有 $M>m$，否则 $g$ 与 $\phi$ 只差倍数及常数。对 $g-m\phi$、$M\phi-g$ 使用上式，利用 $K\phi=\lambda_2^{an}\phi$、$Kg=\lambda^{an}g$，得到
$$
 (\lambda/\lambda_2)^{an}(M-m)
  \le M-m-\delta\bigl[B(g-m\phi)+B(M\phi-g)\bigr]
  =(1-\delta)(M-m).
$$
这证明单根及 (2) 的能级分离。$\lambda_2$ 本身的上下界由[传递谱 (2)、(3)](transfer.md)得出。横向平移和 $f(\xi)\mapsto -f(-\xi)$ 与 $P$ 交换，且将 $\phi$ 送到范数相同的递增本征函数，故 $\phi$ 平移不变且翻号奇。

## 长柱中逐项的相对逼近

对单调非常数 $f$，置 $b_f=\langle f,\phi\rangle_\pi/\|\phi\|_{L^2(\pi)}^2$。对任意 $h$ 写 $\operatorname{osc}_\phi h$ 为上述 $M-m$。同一证明给
$$
      \operatorname{osc}_\phi(Kh/\lambda_2^{an})
                               \le(1-\delta)\operatorname{osc}_\phi h .
$$
由 (1)，$Kf/\lambda_2^{an}$ 的每一个增量除以 $\Delta_e\phi$ 都与 $B(f)$ 可比。且这些比值的最小值与最大值夹住 $b_f$，因为减去最小倍的 $\phi$ 后仍单调，与 $\phi$ 的协方差非负，最大值同理。$b_f$ 对 $P^l f/\lambda_2^l$ 不变，任一额外的 $P$ 步保留比值上下界。因此存在统一 $C,c'>0$，对任意整数 $l\ge an$、任一相邻有序差，
$$
 \left|\frac{\Delta_e P^l f}{\lambda_2^l b_f\Delta_e\phi}-1\right|
                                   \le C e^{-c'l/n}.                  \tag{12}
$$
尤其 $b_f\asymp B(f)$。对另一单调非常数 $h$ 用 (6) 取正和，得到
$$
 \operatorname{Cov}_\mu(h(Z_0),f(Z_l))
       =\lambda_2^l b_h b_f \|\phi\|_{L^2(\pi)}^2
                          \left[1+O(e^{-c'l/n})\right].
$$
这里相对误差不依赖端面事件是否罕见。收缩发生在同一截面的纵向时间，尚未比较两个不同比例格宽的 $\lambda_2$ 或 $\phi$。
