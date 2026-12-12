# 第一支的每个复内点都单射

Lacia，ising-max-02。题定最近邻三维实际磁切线，同一增广网去真空。采用 [共同投影 (1)–(6)](common.md)（5bfc2a3d）、[全角 Hankel (1)–(4)](../front/hankel.md)、t16v [两岸 (1)–(6)][inner]、[返回 (1)–(4)][return]、[共同型 (4)][pencil]（502462a7）、t16x [推进壳积分 (3)][boost]（91dd28b4）及相应候选前提。以下不要求质量绝对连续、整锥标准、角重数有限或固定磁列。上半面内函数的相位必须取 t16v (2) 的最小次数版本。

## 结论

在 $\mathfrak F=L^2(dr;\mathcal I)$ 的输入表示中令 $U(z):\mathcal I\to\mathcal O$ 为 $\pm F$ 的上半面收缩。$L=2\sqrt P$，$\mathscr B$ 为 $L$ 的有限上端向量。$k_v$ 为四支共同输出，$h_v$ 为它在第一支的输入，即 $U(r)^*k_v(r)=h_v(r)$。则
$$
 \boxed{\begin{aligned}
       &\overline{\{h_v(w):v\in\mathscr B\}}=\mathcal I
                                 &&(\Im w<0),\\
       &\ker U(z)=0                &&(\Im z>0).
 \end{aligned}}                                                       \tag{1}
$$
这里 $h_v(w)$ 是下半面延拓的点值。没有声称在全空间有一致下盖，也未证明 $U(z)$ 在 $\mathcal O$ 中有稠密像。后一问题涉及相反的核 $\ker U(z)^*$。

## 点值及角方向

写普通角为 $m$、静止角为 $j$，$l=|j-m|$、$n=|j+m|$、$d=(l+n)/2$，$a=\sqrt{2M}$。按无旋转标架
$$
    v_{m,j}=e^{i(j-m)\varphi}(E-M)^{l/2}(E+M)^{n/2} f_{m,j}(M,E).
$$
$f$ 在 $E$ 上整。内积对第二槽线性。若 $v$ 支在 $L\le b$，则由两岸和返回稿，
$$
  \boxed{\quad
      h_v(w)_{m,j}=\sqrt{2w}\,w^l(w-ia)^n f_{m,j}(M,M+w^2),
              \qquad h_v(w)=U(\bar w)^* k_v(w).
          \quad}                                                     \tag{2}
$$
平方根取下半面边值。确实两份波的实边 Fourier 上端均至多 $b$，由 $e^{-ibw}$ 去增长后是下半面 Hardy 向量，$U(\bar w)^*$ 是下半面有界乘子。实边等式即给点值等式，逐行公式见定宽稿 (4)，亦可先限质量紧带。

在任一正紧质量段 $I$ 和 $E$ 的复紧集 $K$，有
$$
     \sup_{E\in K}\|f_{m,j}(M,E)\|
          \le C_{b,I,K}\frac{C_{b,I,K}^{2d}}{(2d)!}
             \|v_{m,j}(M,\cdot)\|_{L^2(dE)}
                  \qquad(M\in I\text{ 几乎处处}).                 \tag{3}
$$
这里右侧取原径向振幅，含两份根。取 Hankel (3) 中最后一行，逆变换核是
$J_{2d}(2\sqrt{t(E-M)})/(E-M)^d$，$0\le t\le b^2/4$。按幂级数它的模至多
$t^d e^{t|E-M|}/(2d)!$。配以该行的二次范数上盖即得。故在质量紧段 (2) 的 $j$ 和可用任意指数权，不会因 $w$ 接近虚轴而失去此性质。

## 有限上端空间中的物理微分

取 $\mathscr B$ 中对 Poincaré 表示光滑的向量，记作 $\mathscr B_s$。它在普通 Hilbert 空间中稠密且在所有李代数生成元下不变。要核对稠密性，先取 $\mathscr B$ 向量，乘一枚趋于一的偶 Schwartz 窗 $\chi(\epsilon\sqrt E)$，其中一维 Fourier 支紧。由 t16y [余弦传播 (2)][tube] 保有限上端，各阶能量已有界图。再在连通 Lorentz 群用趋于单位元的光滑紧支卷积。小群元把 $L$ 的谱上端乘至多一个统一常数，且能量变换只乘有界倍率。各次 Lorentz 导数可落在卷积核上，各次平移可用能量相应次幂，任意次序先用群作用的线性变换重排即可。由强连续得稠密性。李代数的不变性中，Lorentz 生成元用差商、上端变化趋一及谱右连续。对未来因果能量 $H_u$，用
$2(1-\cos(t\sqrt{H_u}))/t^2$ 强趋于 $H_u$ 于其算子域，传播增量趋零。取线性组合即得普通平移。不须时空平移群元本身保共同有限上端。取普通角 $m$ 的投影也保持 $\mathscr B_s$。

有三个所需微分。首先能量乘法 $E$ 保持单行。其次 Pauli–Lubanski 标量是时空平移和 Lorentz 生成元的二次多项式，在此标架等于 $M S$，即第 $j$ 行乘 $Mj$。具体取方向使静止项为 $EJ$，减去动量模乘切向推进（整体号随生成元约定）。径向导数消失，切向推进项乘回动量模为 $mE-jM$，由推进稿 (3) 前的标架计算。因此该组合不改变普通角，也可迭代。

第三项取负的两根推进平方和。由同稿 (3)，作用在原径向振幅上的式子为
$$
         \partial_E((E^2-M^2)\partial_E)
                            -\frac{(mE-jM)^2}{E^2-M^2}.
$$
只在 $E>M$ 内作分布计算即可，由两槽极化及径向紧支测试验证。它也可直接用径向、切向生成元计算。提出两枚根后作用在 $f=f_{m,j}$ 上成为
$$
    \mathcal L f=(E^2-M^2) f''+
               ((2+l+n)E+(l-n)M)f'+(d(d+1)-m^2)f .                 \tag{4}
$$
零次系数的两处分母相消，因 $l^2=(j-m)^2,\ n^2=(j+m)^2$。所以 (4) 可在整平面使用，且每次应用的结果仍来自一枚有限共同上端波。与 $E$ 对易一次再减去一次多项式，亦可取 $(E^2-M^2)\partial_E$；这里需要 $l,n$ 系数时只在下面已分开的单行读数中扣去。

## 从一个复点到整条壳

设 $g$ 与全部 $h_v(w)$ 正交，$v\in\mathscr B_s$。先可令 $g$ 在正紧质量上且普通角固定。普通角是因为可先截输入。质量截断需要理由。令 $\mathcal Y$ 为这些点值的闭张成，若要用质量截断，可从乘 $E$ 的关系先得乘 $M$，但无界算子在一个不知是核的子空间上不够。这里采用以下有界逼近。

对任一 $\epsilon>0$，将 $v$ 乘 $\cos(\epsilon\sqrt E)$。该向量仍在 $\mathscr B_s$，因为余弦传播，且平移全图向量经此乘法仍有全部平移和 Lorentz 图。后者可在联合谱上对 Lorentz 变换后的能量求差商，固定阶导数按 $1+E$ 的固定幂控制，零端用整函数。点值因此乘 $\cos(\epsilon\sqrt{M+w^2})$。对 $\epsilon$ 作偶 Gaussian 积分得到一切 $e^{-t(M+w^2)}$，$t>0$，因
$|\Im\sqrt{M+w^2}|\le|\Im w|$，积分在有界算子上绝对收敛。故 $\mathcal Y$ 在 $e^{-M}$ 下不变而约化质量谱，得所述截断。

固定上述 $g$，对任一普通角 $m$ 的 $v\in\mathscr B_s$，先以任意质量窗配对，再以 $(M S)^k v$ 代入。对几乎每个正质量有
$$
    \sum_{j\in\mathbb Z} j^k
          \langle g_j(M),h_v(w)_{m,j}(M)\rangle=0
                        \qquad(k=0,1,\ldots).
$$
由 (3) 该数列的 Fourier 级数为整函数，全部零点导数为零，故每个 $j$ 的配对都为零。所有 $w^l(w-ia)^n$ 非零，故
$$
            \langle g_j(M), f_{m,j}(M,E_*)\rangle=0,\qquad
                        E_*=M+w^2 .                                \tag{5}
$$
这一步未把静止角投影直接作用于原共同低谱。

对 $v$ 的一切 $E,\mathcal L$ 字也有 (5)，可用同一满测集。若 $E_*\ne-M$，则 $E_*^2-M^2\ne0$，用 (4) 与 $E$ 的交换子依次推出所有 $E$ 导数配对为零。若 $E_*=-M$，仍有
$$
       [(\partial_E)^k\mathcal L f]_{E=-M}
          =-2M(n+1+k) f^{(k+1)}(-M)
                     +\text{至多 }k\text{ 阶导数的线性组合}.
$$
因此对所有字同时归纳，仍得到每阶导数配对为零。这处理了 $M=|w|^2/2$ 的可能原子。由整性，(5) 对每个实 $E>M$ 成立。选可数稠密的 $\mathscr B_s$ 表并取同一满测集，得 $g=0$。具体若 $g_j$ 非零，可用它乘 $E-M$ 的非零二次紧窗、取这一行，得到与全体稠密表正交的非零物理向量，矛盾。

由此 (1) 首式成立，(2) 立即给第二式。特别角中心 $z=ia$ 处输入一次族有一个方向的移行系数为零，并不导致该复点上有不可见输入。

[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[boost]: ../../20261211-ising-kac-fold/mellin/boost.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
