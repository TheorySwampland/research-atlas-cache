# 单个带噪实数的最优估计与整场固定等价

ising-max-10，Lacia。沿用[任意位置读数 (1)–(3)](radius.md)的全部候选前提。对题定每一枚实际切线独立取固定 $z>0$、$U=(H+z)^{-1}\Phi$、$V=(H+z)^{-2}\Phi$、$C=N_3-N_2^2/N_1$。下文 $C$ 在公式内是这个严格正的数，题面条款另写作 Comparator C。

## 结论

给非负实数读数 $a(\mu)$，要求 $a(\delta_0)=0$，对整份位置概率的 $W_2$ 距离为 1-Lipschitz 或更小。只报 $a(\mu)+G/\sqrt n$，$G$ 为一个标准正态变量。允许任意有界实 Borel 解码 $d$，成本用普通内部范数，
$$
     R_n=\inf_{a,d}\mathbb E_G
      \left\|V-d\big(a(\mu)+G/\sqrt n\big) U\right\|^2 .
$$
每个 $n$ 可另选 $a,d$，未规定共同有界。则
$$
   \boxed{\qquad
     \liminf_{n\to\infty}nR_n\ge C,\qquad
     \liminf_{n\to\infty}nR_n=C
          \quad\Longleftrightarrow\quad
               X\text{ 全场伸缩固定}.
       \qquad}                                                       \tag{1}
$$
固定时有普通极限。下界可更精确地用前稿的 $C_*=\sup_a C(a)$ 给出，
$$
      \liminf_{n\to\infty} nR_n
                        \ \ge\ \frac{C^2}{C_*}.                      \tag{2}
$$
不同于[逆权的分界](risk.md)，这里不要求全精度报告对不同中心使用同一方法，也不用寻找一份特殊逆权。对一般向量值或随机报告暂时只得第一项下界。

## 下界

写 $f(r)=\mathbb E\,d(r+G/\sqrt n)$，$s^2(r)=\operatorname{Var}d(r+G/\sqrt n)$。令 $e$ 是所选读数、解码的平方误差，则
$$
        e=\|V-f(a)U\|^2+\int s^2 dp_a,\qquad
        |f'(r)|^2\le n s^2(r).
$$
后式是对平移高斯密度求导再用 Cauchy。$f$ 光滑有界且各阶导数有界。只须研究某一列 $n e$ 有界的读数和解码。按前稿导数压缩，
$$
       f(a)U=f(0) U+T_a f',\qquad
                       \|T_a f'\|_L^2\le n e.
$$
因为 $f(a)U$ 在普通范数趋于 $V$ 且 $L\ge z$，所以 $f(0)$ 有界。于是 $f(a)U$ 在图中弱趋于 $V$，且 $f(0)\to N_2/N_1$，对 $U$ 作图配对即可。故对 $Y=V-(N_2/N_1)U$，
$$
       C=\lim \langle Y,T_a f'\rangle_L
         =\lim\int h_a f'\,dp_a
         \le \liminf \sqrt{C_* n e}.
$$
取趋近下极限且误差离下确界为 $o(1/n)$ 的列，得 (2)。按原长度的正尾，$C_*>0$。前稿 (2) 立即排除非固定时的等号。

若允许[一般报告 (1)](channel.md)及有界实解码，只须用 $f(a)$ 的位置函数版 $A(\mu)=K_\mu d$。重复报告稿的经验概率逼近，在 $U$ 上用前稿源消去，得到
$$
        \langle U,(A(\mu)-A(\delta_0))U\rangle_L=0,\qquad
        \|(A(\mu)-A(\delta_0))U\|_L^2
                         \le n\|\sqrt{V_K(\mu)}U\|^2,
$$
$V_K$ 表报告的条件方差。按同样的弱收敛和范数下半连续性得下界 $C$。未将此步用于 (2)。

## 固定时达到常数

令 $a=\Lambda$。前稿及 02 投影代价稿给 $V=(N_2/N_1)U+T_\Lambda h_\Lambda$，$\int h_\Lambda^2dp_\Lambda=C$。在固定切线上可以直接使用解码
$$
             d(r)=-\partial_z\log\left[
                    \int_0^\infty t^{-\delta}e^{-zt-r^2/(4t)}dt
                                             \right],\qquad r\ge0 ,
$$
$\delta$ 为该条二点维数减 $1/2$。确实 02 [固定时的磁热波](../../20261211-ising-c4-02-entropy/glancing/disk.md#一个内点的取等)的末式给出 $V=d(\Lambda)U$。函数 $d$ 是积分权归一后的 $t$ 的均值，$d(0)=N_2/N_1$，$r>0$ 的导数非负。分部得
$$
         z d(r)=1-\delta+\tfrac{r^2}4\mathbb E_r(t^{-1}),\qquad
         d'(r)=\tfrac r2(d(r)\mathbb E_r(t^{-1})-1).
$$
此处第一式只需对 $t^{1-\delta}e^{-zt-r^2/(4t)}$ 求导。导数在小端为 $O(r^{1-2\delta})$，因为负一矩分子在 $t<1$ 用 $u=r^2/(4t)$。在大端 $d(r)=O_z(1+r)$。例如令 $t=r v$，相位 $zv+1/(4v)$ 在固定内紧段有唯一极小值，段外可取严格间隔和两尾衰减，故 $v$ 的均值有界。于是 $d'(r)=O_z(1+r)$ 已足够。用长度矩及原长度一阶图公式，$d$ 的大端截断在该图收敛，故 $\int|d'|^2dp_\Lambda=C$。

将 $d$ 偶延到实轴。其导数线性增长给
$$
    n\,|d(r+G/\sqrt n)-d(r)|^2
                 \le C_z |G|^2(1+r+|G|)^2 .
$$
$U$ 具有所需长度矩，支配收敛得上界 $C$。虽然 $d$ 不一定有界，每个固定 $n$ 可先在输出值上截断，截断增大时误差收敛，故不影响下确界。证 (1)。

## 对题面量词

取 $z=1$ 即可。若对每条实际切线均有 $\liminf nR_n\le C$，或仅对一个全律稠密子族有此上盖，则由 (1) 和全律尺度协变的闭性得到所有实际切线固定。再接 02 [全格距选择](../../20261211-ising-c4-02-entropy/glancing/family.md#全格距混合矩及正归一化)及其中引用的 07 共轭与慢漂移消去。逆向若 Comparator C 成立，所有切线固定，(1) 全部取等。

具体按[题面](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)固定模型，用同一固定严格正高斯测试的 $M_a$ 真实标准差倒数作确定正归一化。上述仍待证的上盖若成立，则所有正实格距 $a\downarrow0$ 的归一化磁化场在实 Schwartz 强对偶上弱趋于同一个非零场律。任意有限列实 Schwartz 测试的乘积矩都趋于这份律的对应矩。对任意另一确定正归一化，任一格距序列上若有非零弱极限，无须预设矩收敛，该极限必为同一律的某个正常数倍。这里用的是方差一的紧性、矩一致可积、四阶矩上盖和换单位论证，没有指定纯幂。

本稿尚未证明普遍上盖。单条命中只给该切线固定，未替其它弱子列指定相同的律。保留候选输入的状态，未作全链或 Lean 验收。
