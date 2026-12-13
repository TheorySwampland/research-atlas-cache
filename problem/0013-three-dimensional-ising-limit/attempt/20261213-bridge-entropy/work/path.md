# 八腿不等式与磁对的热路径计价

## 1　有限图上的新不等式

对任意有限铁磁 Ising 图，任意非负场，记
$$
 m_i=E\sigma_i,\quad C_{xy}=\operatorname{Cov}(\sigma_x,\sigma_y),\quad
 b_x^{ij}=\operatorname{Cov}(\sigma_x,\sigma_i\sigma_j),\quad
 P_{ij}=\partial_{J_{ij}}C_{xy}.
$$
$ij$ 可以是新增的零强度键。下式允许所有点重合，求和按两次独立交换的四个有编号项计。
$$
 \boxed{\quad m_k P_{ij}-m_i P_{kj}-m_j P_{ik}
             +\sum_{\substack{(a,b)=(i,j),(j,i)\\(v,w)=(x,y),(y,x)}}
                 b_v^{ak} C_{wb}\ \ge\ 0 .\quad}                   \tag{1}
$$
与[五点三角式](../../20261213-single-source-dynamics/work/triangle.md)相比，这里移动的是要加的键，外标是**截断**二点的导数。路径中的主项系数为一，误差保持两条跨距磁腿的乘积。

### 有编号的八条腿

接一个无场鬼点，$\sigma_g=+1$ 的条件律给原场。依序取 $x,y,i,j,k,g,h,l$ 八条腿，最后三条在同一鬼点。即使重合也保留编号。若 $S$ 是偶数个腿的集合，写 $[S]$ 表增广无场图上的自旋乘积期望，$\langle S_1,\ldots,S_p\rangle$ 表 $[S_1]\cdots[S_p]$，$p\le4$。下述各项都把八腿分为若干偶块，$hl$ 单独成块时给一。直接展开有
$$
\begin{aligned}
 D(i,j,k)&=m_k P_{ij}\\
 &=\langle kg,ijxy,hl\rangle-\langle kg,ij,xy,hl\rangle
  -\langle kg,ijxh,yl\rangle-\langle kg,ijyh,xl\rangle
  +2\langle kg,ij,xh,yl\rangle ,\\
 B(i,j,k;x,y)&=b_x^{ik} C_{yj}\\
 &=\langle ikxg,jy,hl\rangle-\langle ikxg,jh,yl\rangle
  -\langle ik,xg,jy,hl\rangle+\langle ik,xg,jh,yl\rangle .
\end{aligned}                                                       \tag{2}
$$

按[五点稿第 1 节](../../20261213-single-source-dynamics/work/triangle.md)用四副本，将四个原自旋变为 $T,A,B,D$，颜色为 $00,10,01,11$，最后一行带负号。回代时依次把 (2) 里各块给编号为 $10,01,11,00$ 的**原副本**，对应矩阵的第 3、2、4、1 列。原副本编号 $(u,v)$ 到颜色 $(a,b)$ 的逆变换系数为 $2^{-1}(-1)^{au+bv+ab}$。令 $f=S_1\cup S_3$，$q=S_2\cup S_3$，空缺块视为空集。对一份固定的无色记录，八腿允许的第一位组成子空间 $V$，第二位独立地也是 $V$。这是逐边作指数展开，固定各边重数和每站先验类型后，轴站各色相同，混合站各色异或为零，非零记录各站总次数为偶，两位有相同的齐次线性约束，任意允许边值表的内部解数相同。故 $V$ 在偶子空间内且含全一向量，后者因全部腿和内部各边副本均赋一可行。记录的其余系数共同非负。

记 $\cdot$ 为二元内积。每项 $\langle S_1,\ldots,S_p\rangle$ 在该记录上的系数，除去共同的 $2^{-8}|V|$，正好是整数
$$
      W_V(f,q)=\sum_{a\in V:\ q+a\in V^\perp}(-1)^{a\cdot f}.
                                                                    \tag{3}
$$
这由先求和第二位得出。特别重要的约束来自同一鬼站。令 $U$ 由 $gh,hl$ 两个二元向量生成。若鬼站为轴型，则 $U\subset V^\perp$，若为混合型则 $U\subset V$，因为同时翻两条同站腿不改变该站约束。

### 整数检验

为便于逐项复算，给出全部有限计数。将 (2) 中乘积替换为 (3)，记 $d$ 为 $D(i,j,k)-D(k,j,i)-D(i,k,j)$ 的值，$b$ 为四项 $B$ 之和。$V$ 除掉全一向量后在六维空间内，符合鬼站约束的计数如下。

| $d$ | $b$ | 数目 |
|---:|---:|---:|
| $-8$ | $8$ | 8 |
| $-8$ | $16$ | 4 |
| $-4$ | $4$ | 8 |
| $0$ | $0$ | 82 |
| $0$ | $4$ | 16 |
| $0$ | $8$ | 8 |
| $4$ | $8$ | 4 |
| $8$ | $0$ | 4 |

以下是仅用整数的完整复算程序。子空间按末位为零的核和末位为一的陪集递归，无重复无遗漏。选择 $l$ 位为零的代表，$h$ 位由偶性确定，故只有前六位自由。(3) 只对代表求和使所有系数同时再除二，表中即用此约定。

```python
from collections import Counter

def subspaces(n):
    if n == 0:
        yield (0,)
        return
    for S in subspaces(n-1):
        yield S
        seen = set()
        for i in range(1 << (n-1)):
            if i not in seen:
                coset = tuple(i ^ a for a in S)
                seen.update(coset)
                yield S + tuple(t + (1 << (n-1)) for t in coset)

def parity(x):
    return x.bit_count() % 2

x, y, i, j, k, g, h, l = (1 << r for r in range(8))

def W(A, B, C=0, D=0):
    f, q = A | C, B | C
    return sum(1 - 2*parity(a & f) for a in reps if (a ^ q) in perp)

def deriv(i, j, k):
    return (W(k+g, i+j+x+y, h+l) - W(k+g, i+j, x+y, h+l)
            - W(k+g, i+j+x+h, y+l) - W(k+g, i+j+y+h, x+l)
            + 2*W(k+g, i+j, x+h, y+l))

def error(i, j, k, x, y):
    return (W(i+k+x+g, j+y, h+l) - W(i+k+x+g, j+h, y+l)
            - W(i+k, x+g, j+y, h+l) + W(i+k, x+g, j+h, y+l))

table = Counter()
for S in subspaces(6):
    reps = [a + h*parity(a) for a in S]
    V = set(reps) | {255 ^ a for a in reps}
    perp = {t for t in range(256) if all(not parity(t & a) for a in V)}
    if not any({g+h, h+l} <= T for T in (V, perp)):
        continue
    d = deriv(i,j,k) - deriv(k,j,i) - deriv(i,k,j)
    b = sum(error(a,c,k,v,w) for a,c in ((i,j),(j,i))
            for v,w in ((x,y),(y,x)))
    table[d,b] += 1
    assert d+b >= 0
print(sorted(table.items()))

```

每行都有 $d+b\ge0$，故对记录按非负权复原得到 (1)。全程级数绝对收敛，不需将不同标号的同站腿先约掉。


## 2　正相路径与唯一缺少的局部输入

下文沿 [负向中面偏置](isolation.md) 的原列、候选输入与单位，取 $t\in I\Subset(0,\infty),\,s=0+$，$u=u_R$。$x,y$ 先固定，$a,b$ 表中间的站。
$$
 D_{ab}(x,y)=-u^4 P_{ab},\quad
 H_e(x,y)=-u^2\lambda_R P_e,\quad
 c(v,z)=u^2 C(v,z).
$$
这是无限正相下的局部协方差表达式，$e$ 表近邻键。由平移不变性，各 $m$ 相等且正。GHS 给 $0\le b_v^{ak}\le m(C_{va}+C_{vk})$。因此对任意路径 $i=i_0,\ldots,i_p=j$ 有
$$
 D_{ij}\le\sum_{\nu<p}D_{i_\nu i_{\nu+1}}+
 K\sum_{\nu<p}\sum_{a,b\in\{i_\nu,i_{\nu+1},j\}}
                                        c(x,a)c(y,b).             \tag{4}
$$
即在 (1) 中把 $i,k,j$ 分别取为 $i_\nu,i_{\nu+1},j$ 后相加。所有项可先在有限正盒中写 (1)，然后耗尽。误差中即使磁腿落在相距很远的 $a,b$ 也允许，下面会用横向端窗吸收。

为明确路径的应用，提出以下**未证局部输入** (L)。当 $a,b$ 距离介于两个固定小正物理数，$x,y$ 距这两站均超过固定大物理数时，
$$
 D_{ab}(x,y)\le
       \frac{K}{R^3}\sum_{\substack{e\text{ 近邻}\\
                         \operatorname{dist}(e,a)\le K R}}
                      [H_e(x,y)]_+
                      +K c(x,a)c(y,a).                            \tag{L}
$$
$[q]_+=\max(q,0)$。所需距离区间可取 $[\delta,4\delta]$，$\delta>0$ 固定充分小。只需此局部上盖在下文的平移和、端点平均意义下成立。若右边给的是不带正部的和，也足够。t1 [局部热差](../../20261212-ising-cft-independent/response.md)针对有序增键的响应，这里的 $P_e$ 含三项有号差，不能逐项引用后再相消。

**条件结论。** 若有 (L)，则
$$
 \boxed{\quad
 \int_I |f_k(t,0)/(k/R)-\Delta_R(t,0)|\,dt\le K(k/R)^{-1/2}.
                                                               \quad} \tag{5}
$$
这里 $k/R$ 充分大，$f_k$ 见[中面稿](isolation.md)。故 $\Delta_R(t,0)\to m_X(t,0)$ 于 $L^1_{\mathrm{loc}}(dt)$，且在 $m_X(\cdot,0)$ 的每个连续点收敛。由[共同谱底 (3)](../../20261213-single-source-dynamics/work/threshold.md)，至多可数个温度留下例外。

## 3　宽端窗和总热预算

令 $N=n/R$ 充分大。取 $x,y$ 的纵坐标分别为 $0,n$，横向各自在同一边长 $K_1 n$ 的格方片上独立均匀，$K_1$ 固定充分大。以横线表此平均。沿用[中面稿 (3)–(4)](isolation.md)的 $c_k,L_k$。有
$$
 a_n=\overline{c(x,y)}\asymp N^{-2} L_n,\qquad
        c_n\le K L_n\le K'(1+N)^2 c_n.                             \tag{6}
$$
第二式左边可由一范数轴值下盖在半径 $R$ 的横盘求和。第一式用两片重叠，落在位移不超过 $K_1 n/2$ 的横向和已占至少一半，由普通指数和 (3) 的下盖。比例常数可依 $K_1$。还用到如下平移估计。若 $a,b$ 的纵坐标在第 $l$ 层的固定物理厚度内，$n/5\le l\le4n/5$，则
$$
 R^{-2}\sum_{w\in\mathbb Z^2}\overline{c(x,a+w)c(y,b+w)}
    \le K N^{-2} L_l L_{n-l}\le K a_n.                             \tag{7}
$$
$w$ 补零纵坐标。第一条腿用端窗平均取上确界，第二条腿直接横向求和。$L_l$ 移固定物理厚度损失有界，且 $L_l L_{n-l}\le L_0 L_n$，均由对数凸性及 $L_0$ 上盖、小正时间下盖，见[质量正则性第 1 节](../../20261213-single-source-dynamics/work/gapvelocity.md)。这一步完全不需限制两个横坐标的相对距离。

定义
$$
       \mathcal H(t)=\frac1{3R^3}\sum_e \overline{[H_e(x,y)]_+}.
$$
有
$$
                    \int_I\frac{\mathcal H(t)}{a_n(t)}\,dt\le K N. \tag{8}
$$
确实去掉正部的和是 $-\partial_t a_n$。固定格、固定窗先在正场求导，再由[正支光滑稿第 1 节](../../20261213-single-source-dynamics/work/smoothcold.md)的分群尾界在温度积分中下降至零。此处固定格容许有依赖格距和端距的支配常数。负部由[五点稿 (5)](../../20261213-single-source-dynamics/work/triangle.md)逐键上盖，即用 $b_x^e C_{iy}/m+b_y^e C_{ix}/m$ 上盖 $[P_e]_+$，$i$ 为键起点。两窗平均后，$y-x$ 的横向位移概率至多 $K/(N R)^2$，故负部总和由[质量正则性 (3)](../../20261213-single-source-dynamics/work/gapvelocity.md)所用的热磁与磁磁纵向卷积上盖为 $K(1+N)L_n/N^2$。该卷积估计本身只用[正支 (5)](../../20261213-single-source-dynamics/work/ordered.md)、普通指数和 $um$ 一致正下界，全部适用于零场正相。由 (6)，除以 $a_n$ 后负部已逐点至多 $KN$。全和除以 $a_n$ 积分只需两端 $\log a_n$ 的差，由 (6) 仍至多 $KN$，得 (8)。

## 4　把最坏的中面磁亏损转成一对块磁化

以下先在无限正相记述。令 $X,Y$ 为端窗的 $u$ 倍中心化自旋平均。把纵坐标落在中间一半的格层铺成厚度 $h_0\lfloor R\rfloor$ 的片带，首尾各余下不足一带的部分舍去，$h_0$ 为充分大的固定整数。每带以 $l$ 表其中一枚中层的坐标。取
$$
                b_l=K_0(1+l/R)^2c_l,\qquad b'=b_{n-l}.
$$
在带外两侧各隔 $\lfloor R\rfloor$ 层，分别将 $X,Y$ 投影到这两层，得 $A',B'$，给全图加密度
$$
               F'=(b_l-A')(b'-B')/Z,\qquad Z=b_l b'+a_n .
$$
由[中面稿 (5)](isolation.md)及有界移层，$K_0$ 足够大时两因子均正。每个投影的绝对值还至多固定常数，由端点处固定小物理盒内任意边界的磁化上盖及 FKG。故 $0\le F'\le e^{K_2 N}$，由 (6) 的下盖。以 $\mu$ 表此带的偏置律，与原律 $\pi$ 有 $\mu\le_{\mathrm{st}}\pi$。对带内任一层，其偏置边际恰是[中面稿 (6)](isolation.md)的同型偏置，以本带公共的 $b_l,b'$ 计。于是该层的熵满足
$$
 \log(1+a_n/(b_l b'))\le H
     \le K u R^{-2}\sum_{z\text{ 在该层}}
                                  (E_\pi\sigma_z-E_\mu\sigma_z).
                                                                    \tag{9}
$$
这是该稿 (6)–(8)，外层距中央各层至少 $\lfloor R\rfloor$，振荡估计不变。可先在有限正盒作证。对带内任意自旋函数 $G$，有
$$
 Z(E_\pi G-E_\mu G)
       = b_l E_\pi(YG)+b' E_\pi(XG)
                       -E_\pi[XY(G-E_\pi G)].                      \tag{10}
$$
这是给定带内自旋后两侧条件独立的直接结果。在有限盒耗尽时，可由此式识别所有有限边际，(9) 的边圈消失及无穷尾的支配同[中面稿 (10)](isolation.md)，只须在固定 $R,n$ 下先对两端平均。无限正相中的分隔也可由极端正相的条件规格取得，或始终采用上述有限盒定义的极限。以下只需 (10)、有序性和密度上界，均对此极限有效。

取横向边长相当于 $\ell R$、纵向占整个带的块 $U$，其中 $\ell=K_3\sqrt N$。以这种块铺横截面，可将边长舍入成 $h_0\lfloor R\rfloor$ 的整倍。记 $S_U=u|U|^{-1}\sum_{z\in U}\sigma_z$。这里使用[定厚截面稿第 1 节](../../20261213-single-source-dynamics/work/foil.md)证明中的**单份**磁化面积偏差，$h_0$ 按该稿粗胞直径取定。对某个 $m_0>0$ 有
$$
                       \Pr_\pi(S_U<m_0)\le K e^{-c\ell^2}.
$$
且 $S_U$ 在原律下四阶矩一致有界，由固定物理胞的磁矩界与 Jensen。令 $V$ 为 $U$ 沿一个横向坐标平移两倍块边长所得。由有序耦合，在两份偏置块平均都至少 $m_0$ 时，原律与偏置律的乘积差至少 $m_0$ 乘 $U$ 上的单块差。补事件用 Cauchy、四阶矩和 $F'\le e^{K_2N}$，取 $K_3$ 足够大得到
$$
       m_0(E_\pi S_U-E_\mu S_U)
               \le E_\pi S_U S_V-E_\mu S_U S_V+K e^{-N}.            \tag{11}
$$
给 (9) 在本带逐层平均，横向只保留碰到半径 $K_4 n$ 方片的整块，$K_4$ 充分大。遗漏部分由 (10) 和三点的 GKS 上盖，配合 $Z\ge a_n$ 与 (6) 及普通指数支付 $K e^{-N}$。这里缩放三点的上盖是 $um$ 乘两条缩放磁二点的和，故没有格距损失。保留块的总物理横面积至多 $K N^2$，(11) 的失败费用可吸收。

现在将 (10) 用于 $G=S_U S_V$。前两项用 $b_x^{ij}\le m(C_{xi}+C_{xj})$，各块乘物理横面积后加总，至多 $K(b_l L_{n-l}+b' L_l)$，除以 $Z$ 后至多常数。最后一项正是 $i,j$ 在 $U,V$ 中均匀独立取点时的 $\overline{D_{ij}}$ 的平均。故
$$
 \log(1+a_n/(b_l b'))
       \le K+\frac{K}{Z}
         \sum_U \frac{|U|}{R^3}
           \operatorname{avg}_{i\in U,j\in V}\overline{D_{ij}}.     \tag{12}
$$
这里按带厚乘除的固定常数保留在总和外，各块尺寸相同，未逐块放大有号量。


## 5　路径平移和望远镜

固定 $d=j-i$。沿三轴依次走，每步格长在 $\delta R$ 与 $4\delta R$ 之间，余下的短段可在同轴附近走两步，偏离对应坐标区间至多 $4\delta R$。所有位置只依相对位移，再整体平移到 $i$，故沿途纵坐标都在原带固定厚度的扩大内，总步数至多 $K\ell$。在 (4) 各短边使用 (L)，得到非负上盖。对固定 $d$，(12) 的路径和中起点只取每个 $i$ 一次，且每个步骤的参考热盒中心是起点的固定平移，所得体元是 $R^{-3}$ 乘格点计数，另有位移权 $|V|^{-1}$。可能的 $d$ 数目至多 $K|V|$，所以不会为位移再付 $\ell$ 的幂。

每步的磁腿误差用 (7) 在横向求和后再在有界厚度上积分，代价至多 $K a_n$。热项对近邻键的重叠次数至多 $K R^3$，恰与 (L) 的 $R^{-3}$ 抵消。令 $\mathcal H_l$ 为仅计本带固定厚度扩大内各键的 $\mathcal H$，于是由 $Z\ge a_n$ 得
$$
          \log(1+a_n/(b_l b'))
              \le K\ell(1+\mathcal H_l/a_n).                       \tag{13}
$$
所有带的扩大重叠有界。先在 $\asymp N$ 条带上平均，再对 $I$ 积分，用 (8) 得 (13) 左侧的相应平均积分至多 $K\sqrt N$。

由 (6)，$-\log a_n$ 与 $f_n$ 相差至多 $K\log(2+N)$。由 $b_l,b'$ 的定义，(13) 因而给出
$$
        \int_I\operatorname{avg}_l (f_l+f_{n-l}-f_n)\,dt
                       \le K\sqrt N .
$$
所有 $l$ 均位于中间一半。按[中面稿第 4 节](isolation.md)的凹性和望远镜证明，$n=2k$ 时得 (5)。固定物理时间传原列，再令时间趋于无穷，得所称 $L^1$ 收敛。格上 $\Delta_R(t,0)+Kt$ 一致非减，直接用[质量正则性 (3)](../../20261213-single-source-dynamics/work/gapvelocity.md)的纵向卷积证明，所需零场输入已在 (8) 中说明。故在极限的连续点用两侧短区间平均即可逐点收敛。

(1)、(4)、(8)、(12) 不依赖 (L)。第 5 节单独需要它。沿微观最近邻路径直接迭代 (4) 会付出每物理单位 $R$ 个步骤，不能代替短磁对向热键的比较。

