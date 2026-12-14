# 不取导数的真实压力下盖，任意短程多体补偿均有效

## 1　换成真实相对熵

采用[联合下界](tracebalance.md)和[局部盒对](tracebalancecell.md)的记号及候选输入，另用 t13s [临界有号次高斯 (1)][sg]。仍在原格。令
$$
   \mu_Y=\frac{e^Y\mu}{E_\mu e^Y},\qquad
   J=(R/L)^2\inf_Z {\rm KL}(\mu\Vert\mu_{F+Z}),
$$
$Z$ 仍允许任意支撑直径至多 $m_0/10$ 的项的有限和。方向是原真空相对变形后的律，所以等于对数压力减去在原点的切线。对所有有限剂量，不要求保持铁磁或平移不变，下述纸面候选成立，
$$
 \boxed{\quad
    \sqrt{\mathcal E}\le C\!\!\sum_{\substack{s\ \mathrm{二幂}\\
                    m_0/2\le s\le 2m}}
      \min\left\{\epsilon,(s/R)^{3/2}\sqrt{(1+\epsilon)J}\right\}.
       \quad}                                                      \tag{1}
$$
特别保持零剂量反射振幅 $\sqrt{\mathcal E}\ge a>0$，而 $\epsilon$ 足够小，则
$$
       J\ge c(R/m)^3\epsilon^2\exp(ca/\epsilon)
               \qquad (0<\epsilon\le\min(1,c_1a)).
                                                                    \tag{2}
$$
左端为真正单位横向面积的相对熵。没有把零剂量反射读数替换为有限剂量反射读数。[反向制备](tracebalancedose.md)证明小固定 $a$ 时指数阶可达到。

## 2　线性响应可用有界函数实现

沿用[局部盒对 (2)–(4)](tracebalancecell.md)。对格盒 $U$ 边长 $\asymp s$，取支在固定缓冲内的截断平面波 $\phi_{U,p}$。令 $\Delta_U$ 表减去给定 $U^c$ 的条件均值。关键是
$$
      \frac{g_s|\phi_{U,p}^\top f|}{1+|p|}
                \le C E|\Delta_U(f\cdot\sigma)| .                  \tag{3}
$$
这里 $f$ 为任意实格源，特别允许在缓冲区内任意变号。补充[分盒稿第 5 节](cellcost.md)所需的格上细节。令
$$
    \mathcal D(w)=\langle w,Qw\rangle+V(s)^{-1}\|w\|_2^2,\qquad
    N_B(f)=\sup_{\operatorname{supp} w\subset B,\ \mathcal D(w)\le1}
                                               |w^\top f|.
$$
对支在 $U$ 内、一步差至多 $A/s$、模至多一的截断 $\chi$，$A\ge1$，有
$$
                \mathcal D(\chi w)\le C A^2\langle w,Qw\rangle .    \tag{4}
$$
事实上 $\sum_{3U}|w|^2\le C V(s)\langle w,Qw\rangle$，由 $G$ 在 $3U$ 的行和与对偶。$Q$ 的型可比于
$\sum_{a\ne b}|w(a)-w(b)|^2/(|a-b|^3 V(|a-b|))$。上侧按[精度比较](directtail.md)及滑动幂在 Fourier 空间分二幂求和，下侧在波数 $k$ 取半径 $\asymp 1/|k|$ 的一片，离零紧集取最近邻项。对两点均在 $3U$ 的项作乘积差分，击中截断的和至多 $CA^2/V(s)$ 乘局部平方和；另端在 $3U$ 外时同样由尾和控制。这给 (4)。

取同心盒 $B_0\subset B_1\subset\cdots\subset U$，$B_0$ 包住截断平面波，相邻间距 $\asymp 2^{-j}s$，用完最后一个间距仍留固定比例的余地。在间距降至固定大常数时停止，共 $k=\log_2s+O(1)$ 层，可先在实坐标取盒再裁格。令 $D=E|\Delta_U(f\cdot\sigma)|$。按[盒对 (4)](tracebalancecell.md)将其中 $l_0$ 选为间距的小固定比例，得
$$
      N_{B_j}(f)\le C 2^{Cj}\|\Delta_{B_{j+1}}(f\cdot\sigma)\|_2 .
$$
残差一次范数至多 $2D$。四次范数至多 $C2^{Cj}N_{B_{j+2}}(f)$，只需先把 $f$ 乘支在 $B_{j+2}$、等于一于 $B_{j+1}$ 的截断，再用有号次高斯和 (4) 的对偶。插值得
$$
       N_{B_j}(f)\le C2^{Cj}D^{1/3}N_{B_{j+2}}(f)^{2/3}.
$$
末端有 $N_{B_k}(f)+N_{B_{k-1}}(f)\le C s^C D$。确实每个内点 $z$，单站残差一次范数为 $|f_z|E[1-E(\sigma_z\mid z^c)^2]\ge c |f_z|$，由最近邻有限能；又至多 $2D$。以 $\mathcal D$ 的第二项粗估即可。迭代时末项幂为 $(2/3)^{\lfloor k/2\rfloor}$，足以吸收该多项式。得到 $N_{B_0}\le C D$。代入平面波的 $\mathcal D$ 上界即证 (3)。

由有限维一次范数对偶，可对实部或虚部
$w=g_s\operatorname{Re}\phi_{U,p}/(1+|p|)$ 或相应虚部，找到只读盒和它一层外壁的 $Y_U$，满足
$$
   |Y_U|\le C,\qquad E[Y_U\mid U^c]=0,\qquad E[Y_U\sigma_a]=w(a)
                                  \quad(a\in U).                  \tag{5}
$$
具体在 $\Delta_U(f\cdot\sigma)$ 的像上以 $f^\top w$ 定义有界泛函，延拓到该有限资料的一次空间，取代表后再减去给定外壁的均值即得。

## 3　一对盒只改联合律，保留两个条件边际

在[盒对 (1)](tracebalancecell.md)的每对 $U_i,W_i$ 中，按 $b_i$ 选择平面波，分别选实或虚部并调符号，使 $w_{U_i}^\top K w_{W_i}\ge c b_i$。零时可取零代表。只取同色各对，给定全部这些盒以外的资料，按原律各盒条件独立。记 $r_i$ 为两张外壁的边际乘积相对其真空联合律的密度。它只读这两张壁，且有固定共同上盖。对 $0\le t_i\le c_0$ 充分小，用
$$
               \prod_i (1+t_i r_i Y_{U_i}Y_{W_i})
$$
重权原律，记所得概率为 $\nu$。每因子在 $[1/2,3/2]$ 内，且由 (5) 逐壁保留这对各自的单盒条件边际和外界边际。各对在给定外界后相互独立。因此
$$
     {\rm KL}(\nu\Vert\mu)\le C\sum_i t_i^2,\qquad
       E_\nu(F+Z)-E_\mu(F+Z)=2\sum_i t_i\,w_{U_i}^\top K w_{W_i}.
                                                                    \tag{6}
$$
第一式按条件乘积用 $(1+v)\log(1+v)-v\le C v^2$。第二式中，只要每对最多读一盒，所有联合边际完全不变，故所有补偿项均不贡献。两端分属同一对时，给定外壁后的两份 $E[Y_U\sigma_a\mid U^c]$ 型量相乘，再由 $r_i$ 恢复两张独立壁，恰得 (5) 电荷的乘积。所用壁的厚度固定，不需改变盒间的其它自旋。

对原格真压力取 (6) 的熵变分下盖，选 $t_i=c\min(b_i,1)$，再对固定数目的颜色求和，得到
$$
    \sum_i\min\{b_i^2,b_i\}
          \le C\big(\log E_\mu e^{F+Z}-E_\mu(F+Z)\big).             \tag{7}
$$
因 $\max b_i\le C\epsilon$，得 $\sum_i b_i^2\le C(1+\epsilon)(L/R)^2 J$。在[联合下界 (4)](tracebalance.md)中以此替换方差，其余证明原样给 (1)–(2)。这里变分试验 $\nu$ 保持短程边际的要求比仅仅在热方向上消去首阶更强。

[sg]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md

