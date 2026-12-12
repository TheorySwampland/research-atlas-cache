# 多个完整间隙中的收缩与区间交互

在[内外相对乘法](product.md)的前提外，用 t13s [任意实背景的交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)。只比较同一个原格上的多组场。结论允许两端之间已有任意多组非空的场，端点效应仍以相对间隙个数指数衰减。每组及总场的磁响应可以很小。

## 几何与结论

取足够大的平方整数 $L=K^2$，$R_i=L^i$，$i\ge1$。第 $i$ 组 $h_i$ 为任意实场，允许硬钉或空组，支在
$$
                         R_i/2\le|x|_\infty\le 2R_i .
$$
各组支撑不同。假设每组单独的远端截断比 $b(h_i)>0$，则[乘法 (3)](product.md#截断二点与重复放置)保证每个有限组和的截断比都正。记
$$
       H_{a:b}=\sum_{j=a}^b h_j,\qquad B_{a:b}=\log b(H_{a:b}),
             \qquad B_{a:b}=0\quad(a>b).
$$
对 $a<b$，有与 $L$ 及整份场表无关的 $c,C>0$，
$$
 \boxed{\quad
      |B_{a:b}-B_{a+1:b}-B_{a:b-1}+B_{a+1:b-1}|
                     \le C L^{-c(b-a)} .
        \quad}
 \tag{1}
$$
若整个几何再共同放大固定整数倍，证明不变。下文把第一组与空组比较，实际也允许对第一组选任意两种给值，只要各自的磁响应严格正。

## 两种内历史在第 $j$ 个界面上

固定 $a$。记 $\ell=1,2$ 为第一组存在、缺席这两种情形，其后各组相同。对 $j\ge a$，取界面 $\Sigma_j=\partial Q_{K R_j}$。仅用到第 $j$ 组，定义
$$
        A_j^\ell(\xi)=E_\ell[\sigma_0\mid\sigma_{\Sigma_j}=\xi],
                    \qquad
        M_j(\xi)=E[\sigma_0\mid\sigma_{\Sigma_j}=\xi].
$$
$M_j$ 内无场。用 $\Delta$ 表任意一对有序界面记录的差。$M_j$ 对每次真实翻正严格增加，因有限盒连通且键严格正。由[相对乘法 (1)](product.md#任意有序外记录)，
$$
       \Delta A_j^\ell=c_j^\ell [1+O(K^{-\eta})]\Delta M_j ,
 \tag{2}
$$
$c_j^\ell$ 是该历史到 $j$ 的总截断比。界面全支撑，所有比较均可逐张表使用。

在 $\Sigma_j$ 上记 $u_j$ 为两种历史的界面边际密度之比，分子取历史一。因为此界面以外没有不同的场，它亦是两种内部配分之比乘一枚与记录无关的常数。设 $d_j=g_{K R_j}$。则
$$
 \begin{aligned}
      \|u_j-1\|_\infty&\le C\delta_j,\\
      |\Delta u_j|&\le C\delta_j\,\Delta M_j/d_j,\qquad
        \delta_j=K^{-\alpha} L^{-\alpha(j-a)}
 \end{aligned}
 \tag{3}
$$
可用某个固定 $\alpha>0$。这一步保留第一组距当前界面的全部增益。

先给定中间壳 $\partial Q_{4R_j}$。该壳的两种历史边际密度比 $v$ 满足
$$
               \|v-1\|_\infty\le C L^{-\alpha(j-a)} .
$$
当 $j>a$，将共同场 $h_{a+1},\ldots,h_j$ 作背景。第一组的权与壳的任何一张记录之间相对密度比的对数绝对值至多 $C g_{4R_j}/g_{2R_a}$，这正是[有背景的交叉比](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)在两组远隔记录上的结论。第一组为实场时，对其各图样非负加权，界保留。$j=a$ 时固定倍率的分块上盖即够。

以 $U$ 为历史二到 $j$ 的归一权。由壳分隔，$u_j$ 是
$$
          u_j(\xi)=1+
            \frac{E[U(v-1)\mid\sigma_{\Sigma_j}=\xi]}
                 {E[U\mid\sigma_{\Sigma_j}=\xi]} .
$$
分子所投影的函数无场均值为零，一次范数至多 $C L^{-\alpha(j-a)}$。分母为 $1+O(g_{K R_j}/g_{4R_j})$。分别用有号磁首项和有序边界相对投影，分子的上确界多得 $g_{K R_j}/g_{4R_j}$，有序差上盖则为 $C L^{-\alpha(j-a)}\Delta M_j/g_{4R_j}$。分母的有序差至多 $C\Delta M_j/g_{4R_j}$。求商后用滑动幂，缩小 $\alpha$ 即为 (3)。

## 一个间隙

用 $T_\ell$ 表在添入共同的第 $j+1$ 组后，将 $\Sigma_j$ 读数给定 $\Sigma_{j+1}$ 的条件期望算子。于是
$$
       A_{j+1}^\ell=T_\ell A_j^\ell,\qquad
       T_1 f=\frac{T_2(u_j f)}{T_2 u_j}.
 \tag{4}
$$
第二式因为条件于 $\Sigma_j$ 后，外侧新增的权和外记录的条件律与内侧历史无关。两算子保持递增性。

定义有序差比的端点
$$
        m_j=\min\frac{\Delta A_j^1}{\Delta A_j^2},\qquad
        M_j^*=\max\frac{\Delta A_j^1}{\Delta A_j^2},\qquad
          e_j=M_j^*/m_j-1 .
$$
仅取有差异的有序记录对。由 (2)，$m_j>0$，$e_j\le C K^{-\eta}$。先看共用 $T_2$ 时的收缩。若两端不同，令
$$
          f=\frac{A_j^1-m_j A_j^2}{M_j^*-m_j}.
$$
$f$ 与 $A_j^2-f$ 都递增。对这两个函数及 $A_j^2$，在完整历史二到 $j+1$ 的权下用[相对乘法 (1)](product.md)，内读数都在 $Q_{2R_{j+1}}$ 中，最后一段完整间隙仍有 $K/2$ 倍。由此 $\Delta T_2 f/\Delta T_2 A_j^2$ 在所有外记录对上的取值均在 $[0,1]$，且极差至多 $C K^{-\eta}$。确实两份近似常数的比是各自远端磁荷之比，位于 $[0,1]$，零磁荷时相应有序差全为零。因此
$$
       m_j\le \frac{\Delta T_2 A_j^1}{\Delta T_2 A_j^2}\le M_j^*,
              \qquad
       \operatorname{osc}\frac{\Delta T_2 A_j^1}
                                   {\Delta T_2 A_j^2}
                 \le C K^{-\eta}(M_j^*-m_j).
 \tag{5}
$$
两端相同时 $A_j^1-m_j A_j^2$ 为常数，(5) 仍成立。

再换回 $T_1$。由 (2)，在 $A=A_j^1$ 中减去常数后
$$
            \|A\|_\infty\le C c_j^1 d_j,\qquad
             \Delta A\ge c c_j^1\Delta M_j .
$$
故 (3) 给出
$$
    |\Delta[(u_j-1)A]|\le C\delta_j\,\Delta A,\qquad
         |\Delta u_j|\le C\delta_j\,\Delta A/(c_j^1 d_j).
$$
每一个绝对值界可改写成两个递增函数，施以 $T_2$ 后仍成立，右端改为相应的 $\Delta T_2 A$。用 (4) 作商，$T_2u_j=1+O(\delta_j)$，分子上确界至多 $C c_j^1 d_j$，得到
$$
               \Delta T_1 A=[1+O(\delta_j)]\Delta T_2 A .
 \tag{6}
$$
常数中没有前面全部传递系数的倒数。

## 望远镜与区间表示

合并 (5)–(6)，
$$
         e_{j+1}\le C K^{-\eta}e_j+C\delta_j,\qquad
         |\log m_{j+1}-\log m_j|\le C(e_j+\delta_j).
$$
第一式用到了 $M_j^*/m_j$ 已有常数上盖。先固定充分大的 $K$ 下限，再缩小 $c>0$，递推得
$$
          e_j+\delta_j\le C L^{-c(1+j-a)} .
 \tag{7}
$$

最后应比较**真实远端磁荷比**，而不只比较有序差比。令 $c_j^\ell$ 如 (2)。在 $\Sigma_j$ 外取一枚任意远站 $y$。将 $\sigma_y$ 给定 $\Sigma_j$ 的条件预测记为 $B$，它递增且与历史无关。两种历史下的截断二点为各自边际上的 $\operatorname{Cov}(A_j^\ell,B)$。在历史二下由 $m_j,M_j^*$ 及 FKG，
$$
     m_j\le
         \frac{\operatorname{Cov}_2(A_j^1,B)}
              {\operatorname{Cov}_2(A_j^2,B)}
         \le M_j^* .
$$
对充分远的 $y$ 分母严格正，由 $c_j^2>0$。改变边际密度用 (6) 同一乘积差界，现将 $A=A_j^1$ 减其历史一均值。由于 $|\Delta[(u_j-1)A]|\le C\delta_j\Delta A$，
$$
          \operatorname{Cov}_1(A_j^1,B)
             =\operatorname{Cov}_2(u_j A,B)
             =[1+O(\delta_j)]\operatorname{Cov}_2(A_j^1,B).
$$
送 $y$ 至无穷，得
$$
             \left|\log(c_j^1/c_j^2)-\log m_j\right|
                           \le C(e_j+\delta_j).
$$
在 $j=b-1,b$ 两处使用，按 (7) 及 $\log m_j$ 的相邻差界即得 (1)。

令 $\Phi_{i:i}=\log b(h_i)$，$\Phi_{a:b}$ 为 (1) 绝对值内的带号式。两次有限望远镜给出
$$
                \log b(H_{1:N})
                      =\sum_{1\le a\le b\le N}\Phi_{a:b}.
 \tag{8}
$$
这是右边每项只读连续一段字母、长段有统一指数小量的精确展开。不能仅凭 (8) 就断言每个固定长度的区间交互在不同放大倍数间相同。
