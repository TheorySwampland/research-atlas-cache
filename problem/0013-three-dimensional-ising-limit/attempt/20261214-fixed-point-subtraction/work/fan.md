# 在贴光锥的一排磁片间按角序插入热间隔

采用 t13v [面磁能量界 (1)–(5)][energy]、[点插入的两边热上盖][point]、t13s [片迹比较][screen]及[单磁质量稿 (1)][mass]的候选输入和全部上游。$X$ 为题定任意实际切线。记 $g_X(l)=\sqrt{K_X(l)}$，在本篇的正有界长度范围对 $0<s\le t$ 有
$$
          (t/s)^\alpha\lesssim g_X(s)/g_X(t)
                   \lesssim(t/s)^\beta,\qquad
               1/2<\alpha\le\beta<3/4 .
$$
本篇的 $g_X$ 是二点振幅，和[平面代价](transfer.md)的 $g$ 分开。各片均在自己的类空平面读取，以下不假设任意弯曲类空截面的磁律服从 Wick 上盖。

## 1　几何与高矩

取以原点为顶的锥，令 $n_i=n(ih)$，其中 $n(\theta)=(-\cos\theta,\sin\theta)$。$i$ 遍历一段含 $N$ 个整数的区间中的子集，$Nh<1/4$。记
$$
  V(\theta,d)=(1,(1-d^2)n(\theta)),\qquad
                   e_i=V(ih,h)/\sqrt{V(ih,h)^2}.
$$
在法向为单位未来向量 $e_i$ 的仿射平面上取实光滑面窗 $f_i$，固有面积密度满足 $|f_i|\le C h^{-2}$。支撑中的点 $z=(z^0,\rho n(\theta))$ 满足
$$
         c\le z^0\le C,\qquad
             |\rho-z^0|\le C h^2,\qquad |\theta-ih|\le C h.         \tag{1}
$$
选指标时要求不同 $i$ 距离至少为足够大的常数 $J$，只依赖这里的 $c,C$。令 $A_i=\phi(f_i)$ 为平面磁自伴元。它们强对易，和的真空谱矩满足
$$
 \boxed{\quad
   \left[\omega\left(\left|\frac1N\sum_i A_i\right|^m\right)
           \right]^{1/m}
       \le C_1 m^{1/2+\beta}\frac{g_X(h)}{\sqrt N}
                   \qquad (m\ge2\ \text{偶}).
          \quad}                                                     \tag{2}
$$
$C_1$ 对上述几何和 $X$ 一致。共同平移锥顶无影响。只有角序下的比例分离，没有假设多片真空态是乘积。可将 (1) 中每个平面的位置单独选取。

在 $e_i$ 静止系有 $|e_i\cdot z|=O(h)$，因 $V(ih,h)\cdot z=O(h^2)$。又 $|z^2|=O(h^2)$，故片的空间直径也是 $O(h)$。各片总变差有界。在单片上由非负面窗的 Wick 上盖和二点核的局部可积性，
$$
            \omega(|A_i|^m)^{1/m}\le C\sqrt m\, g_X(h).
$$
有号面窗可用正、负部分，或直接对核取绝对值。特别 $m\ge N$ 时 (2) 用三角不等式即足够，因为 $\beta>1/2$。以下可限于 $m\le N$。

## 2　逐片的两种热估计

对未来类时 $w$ 记 $H_w$ 为沿 $w$ 平移的非负生成元，$T_w=\exp(-H_w)$。写 $w\succeq w'$ 表 $w-w'$ 位于闭未来锥，故 $T_w=T_{w'}T_{w-w'}$，后一个因子为压缩。先记录
$$
 \begin{aligned}
       \|T_w A_i T_w\| &\le C g_X(\sqrt{w^2}),\\
       \||A_i|^j T_{s e_i}\|
                       &\le \big(C\sqrt j\,g_X(s)\big)^j
                            &&(0<s\le h,\ j\ge1).                 \tag{3}
 \end{aligned}
$$
第一行用于只出现一次的片，允许 $w$ 与片的法向完全不同。第二行用于重复的片，$j$ 取整数。只用到 $\sqrt{w^2}$ 有界的范围。

第一行取 $w$ 的静止系。由[点插入稿 (5) 前后][point]，每个实时间的平面磁窗夹在两份热时 $\sqrt{w^2}$ 中，算子范数至多 $C g_X(\sqrt{w^2})$ 乘面窗的一次范数。实时间平移与该热算子对易。对实时间体窗逐时刻积分即得同一界乘体窗的一次范数。把原片沿 $e_i$ 方向作时间近似单位，体窗的一次范数不变，因 Lorentz 变换守体积。在两端紧能谱测试上收敛到该片，见[面磁能量界 (3)–(5)][energy]的时间逼近。两端热乘子可作用在这些测试上。故有第一行。这里的 $A_i$ 在 $w$ 静止系未必是同一时刻的窗。

第二行取 $e_i$ 的静止系。在面上把窗切成 $O((h/s)^2)$ 个边长 $c_0 s$ 的小块，记每份磁窗为 $B$。给定相隔 $s$ 的整面资料，每个小块的律相对无条件律有共同上盖，见[片迹比较][screen]及[面磁能量界 (1)][energy]。对每块先用这个上盖，再用 Wick 矩和 $|f_i|\le C h^{-2}$，得
$$
       \mathbb E[|B|^{2j}\mid X_s]^{1/(2j)}
                    \le C\sqrt j\,(s/h)^2g_X(s).
$$
条件 Minkowski 求和去掉 $(s/h)^2$。Markov 半群的条件 Cauchy 再给
$\||A_i|^j T_{s e_i}v\|^2\le\|T_{s e_i}(|A_i|^{2j})\|_\infty\|v\|^2$。时间原点可以移到该面，于是证 (3)。第二行还适用于谱截断，并保证固定 $w$ 时在两端热算子之间撤掉任意固定次幂的谱截断有算子范数收敛。取 $s$ 充分小使 $w\succeq s e_i$，再以高一次幂估尾即可。

## 3　按相邻角距给出不同的虚方向

考虑一次 $m$ 次矩展开，列出出现的不同指标 $i_1<\cdots<i_q$ 及次数 $m_1,\ldots,m_q$，$\sum m_a=m$。记 $\theta_a=i_a h$，
$$
 \begin{aligned}
    d_a&=\theta_{a+1}-\theta_a,&
    v_a&=V((\theta_a+\theta_{a+1})/2,d_a)
                                &&(1\le a<q),\\
    w_a&=\sum_{b<a}v_b,&
    r_a&=\min(d_{a-1},d_a).
 \end{aligned}
$$
两端的 $r_a$ 只取存在的一侧。$q=1$ 的项直接用单片矩。以下 $q\ge2$。先证
$$
 \boxed{\quad
 \left|\omega\left(\prod_{a=1}^q A_{i_a}^{m_a}\right)\right|
    \le (C m^\beta g_X(h))^m
             \prod_{a=1}^q m_a^{m_a/2}
             \prod_{a:m_a=1}(r_a/h)^{-\alpha}.
         \quad}                                                      \tag{4}
$$
几何上有以下两点。

* 将第 $a$ 片平移 $x w_a$ 后，所有片仍两两严格类空，只须 $|x|<c_1/m$。确实对 $a<b$ 令 $D=\theta_b-\theta_a\ge Jh$。原位移 $z_b-z_a$ 的平方至多 $-c_2D^2$，用 (1) 先取 $J$ 足够大即得。对 $a\le k<b$，$|z_a\cdot v_k|+|z_b\cdot v_k|\le C D^2$，因为各方向相差 $O(D)$ 且 $|\rho-z^0|\le C h^2$。对其中任意 $k,l$ 也有 $|v_k\cdot v_l|\le C D^2$。用 $w_b-w_a=\sum_{a\le k<b}v_k$ 展开平方，改变量至多 $C D^2(m|x|+m^2x^2)$。这同时证明原来的强对易性。
* 两个相邻间隔的 $v_k$，各自都满足 $v_k/2\succeq c_3 V(\theta_a,r)$，其中 $0<r\le r_a$。因为 $v_k^2\ge d_k^2$，$v_k\cdot V(\theta_a,r)\le C d_k^2$，取小的固定 $c_3$ 即可。只有一侧时对这一侧成立。特别可同时选 $r=h$，也可取 $r=r_a$。

为证明 (4)，把 $A_{i_a}$ 在 $\pm L$ 谱截断为 $A_{i_a,L}$，记 $B_a=A_{i_a,L}^{m_a}$。在上半平面取标量函数
$$
   F_L(z)=\langle\Omega,
      B_1 e^{izH_{v_1}}B_2\cdots e^{izH_{v_{q-1}}} B_q\Omega\rangle .
$$
实轴 $|x|<c_1/m$ 时是上述平移后的有界自伴对易积的期望，实值且连续。由反射原理延拓到 $|z|<c_1/m$。令 $y=|\Im z|>0$，各相邻热因子分一半给左右，实平移仍为酉。第一及末端的真空可各自加任意热因子。故每个 $B_a$ 都可先用两份 $T_{c_3 y V(\theta_a,h)}$ 夹持。它们的固有热时间 $\asymp yh$。按 (3) 第二行，每片至多
$$
          (C y^{-\beta}\sqrt{m_a}\,g_X(h))^{m_a}.
$$
对固定这样的 $z$，撤截断在各块为范数收敛。撤去后对所有单次片改按第二个几何事实取 $r=r_a$，再用 (3) 的第一行，将费用改为
$$
          C g_X(c_4 y r_a)
                     \le C y^{-\beta}(r_a/h)^{-\alpha}g_X(h) .
$$
无须对截断磁窗预设单次片的改进界。

在半径 $c_1/(2m)$ 的圆周上对 $\log|F_L|$ 作上平均。未改进的共同上盖只含可积的 $-\beta m\log y$ 与常数，故上极限可移入平均。在两枚实边点之外均已有改进。$\log|\sin t|$ 在整周可积，支付的因子至多 $(Cm^\beta)^m$。圆心处，原来的各片强对易，有限阶单片矩和 Hölder 使期望在 $L\to\infty$ 收敛。证毕 (4)。整个证明没有把所有片同时搬到一张欧氏平面。

## 4　把单次片的幂相加

令 $s$ 为 $m_a=1$ 的位置数。对固定的次数顺序，考察
$$
       \sum_{i_1<\cdots<i_q}\prod_{a:m_a=1}(r_a/h)^{-\alpha}
                    \le C^m (N/m)^{q-s/2}
                    \le C^m (N/m)^{m/2}.                           \tag{5}
$$
每个单次位置以左或右间隔的逆幂之和上盖其最短间隔的逆幂，展开至多 $2^s$ 项。每个整数间隔 $l=i_{a+1}-i_a$ 被选 $p=0,1,2$ 次。间隔总和不超过 $N$，可加入因子 $e^m\prod e^{-ml/N}$ 后独立求和。以 $B=N/m\ge1$，
$$
        \sum_{l\ge1}e^{-l/B}l^{-p\alpha}\le C B^{1-p/2} .
$$
$p=2$ 正好用到 $2\alpha>1$。首位置至多 $N=mB$ 种，额外 $m$ 吸收入 $C^m$。这证第一步。因 $m\ge s+2(q-s)$，得到第二步。$q=1$ 时可直接按首位置计。

每种顺序的多项式系数为 $m!/\prod m_a!$。用 $\prod_a(m_a^{m_a/2}/m_a!)\le e^m$，再用至多 $2^m$ 种次数顺序及 $m!\le m^m$，将 (4) 与 (5) 代回 $m$ 次矩，给出
$$
        \omega\left(\left|\sum_i A_i\right|^m\right)
            \le (C m^\beta g_X(h))^m m^m (N/m)^{m/2}.
$$
故 (2) 成立。所用的两个滑动指数作用不同，严格大于半次的一端使单次片配对可和，小端热代价则由 $\beta$ 支付。与[正部迹 (3)](positive.md)配合，能对整排测量使用一次信息上盖。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[point]: ../../20261211-ising-kac-fold/modular/normal.md
[screen]: ../../20261211-tangent-uniqueness/fk/subplane.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
