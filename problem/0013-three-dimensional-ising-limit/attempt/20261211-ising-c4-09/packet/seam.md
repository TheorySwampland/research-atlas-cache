# 随机平面切分的幂余项

Lacia，ising-09。量化[固定深度切分](../cosine/spill.md)及[单表传递 (1)](../tail/cut.md)，保留[切口上盖](../cosine/seam.md)、[有背景两组损失](../cosine/conditional.md)、[相隔组](../cosine/join.md)及[分离记录 (1)](projection.md)所用的候选前提。这里不取极值子表，也无需站距趋无穷。

## 原格

取边长 $R=2^J$ 的立方内非负有限支撑实场 $h$，$Q=Q(h)>0$，$\xi=\mu_h$，$\theta=g(R)Q$。令 $r_j=2^{-j}R$，
$$
   E_j=g(r_j)^2\sum_i\xi(i)\xi(B_{r_j}(i))^2,\qquad
   F_R=\sum_{j=0}^J 2^{-j/2}E_j .
$$
在立方内依次作至多 $B\ge1$ 次坐标平面切分，每次切开已有的一枚矩形，面坐标给定此前历史后密度至多 $B/R$。允许随历史选盒或停止。记最终非空各组为 $D$，定义
$$
    \Delta Q=\sum_D Q(h\mathbf1_D)-Q,\qquad
    A^\times(\xi)=\tfrac16\sum_{i,y,z}\rho(i,y,z)
       \mathbf1_{\{i,y,z\ \text{不全在同一组}\}}\xi(i)\xi(y)\xi(z).
$$
存在模型常数 $C,c>0,N<\infty$，使
$$
   \boxed{\qquad
      E[\Delta Q+A^\times(\xi)]\le CB^N F_R,\qquad
      E|\Delta Q-A^\times(\xi)|\le CB^N\theta^c F_R .
   \qquad}                                                        \tag{1}
$$
站距只要求至少一，可允许硬钉。下文 $C,c,N$ 可逐行变动。若 $CB^N\theta$ 超过某个固定小常数，第二式由首式放大 $B$ 的幂即得；只须证明小量范围的余项。

## 切掉稀疏集

写 $D_0(h_S,h_{S^c})=Q(h_S)+Q(h_{S^c})-Q$，补集限于全表。对一个随机子表 $S$，设每个固定边长 $s\ge1$ 的盒同时含两侧站的概率至多 $Hs/R$，$H\ge1$，且每站属于 $S$ 的概率至多 $\delta\le1$。则
$$
       E D_0(h_S,h_{S^c})\le C H^N(\delta^c+\theta^c)F_R ,
       \qquad E D_0(h_S,h_{S^c})\le CH F_R.                         \tag{2}
$$
先记
$$
        \theta^2 Q=E_0\le F_R,\qquad
        F_R/Q\le C\sum_{j\ge0}2^{-j/2}
                  \min(1,\theta^2 2^{2\beta j})\le C\theta^{c_0}.
                                                                    \tag{3}
$$
这里各球 $\xi$ 质量不超过局部荷也不超过 $Q$，局部荷由整盒上盖 $C/g(r_j)$，故取任意 $0<c_0<\min(1,1/(2\beta))$ 即可。

核对[切口稿 (1)–(4)](../cosine/seam.md)在 $L=1$ 的使用。按原稿的几何二分、任意背景双重望远镜、达到胞内外势 $V_j$ 门槛或两胞相距 $Mr_j$ 时停止。保留其固定常数 $A,A',M$ 及门槛。若走到边长一，此时各非空侧至多含一个站。即使中心距小于 $M$ 也作末端停止，两个站必互异。此时[有背景估计 (2)](../cosine/conditional.md)仍适用其上盖。事实上两单站零背景损失为
$$
              \frac{p_i p_k(p_i+p_k)G(i,k)}{1+p_i p_kG(i,k)}
                         \le p_i p_k(p_i+p_k)
$$
其中 $p_i=\tanh h_i$，两站压差至多 $p_i p_k$；其余背景按同稿 (1) 分成固定近区及远环，远端压差仍用原证。其它有限小层若无法放入界面，可改用该层至多固定个数的站逐对分拆，背景增加不妨，所用单站荷均不超过对应整组的荷。原稿对达到胞的局部荷转为 $\xi$ 的 (3) 只在本层用父胞已通过的门槛，所需的外界面可取 $A'$ 充分大固定。$R$ 有界时也可由有限站上盖直接证明。

故到第 $j$ 层停止的总期望仍至多 $CH2^{-j}\sum_{l\le j}E_l$，常数对 $H$ 线性，因为只在最后用一次跨色概率。若顶层已超过门槛，则 $\theta$ 有固定正下界，$D_0\le Q$ 和 (3) 足够。加和得 (2) 末式。从 $j\ge n$ 起的尾至多 $C H 2^{-n/2}F_R$。又
$$
          E Q(h_S)\le \delta Q+CH F_R .
$$
从 $j=0$ 到 $j<n$，当 $C2^{2\beta n}\theta^2$ 充分小时无坏对，因每个 $V_j\le C2^{2\beta n}\theta^2$。每层的胞对数至多 $C2^{3j}$，用[有背景估计 (2)](../cosine/conditional.md)保留 $S$ 一侧荷不超过 $Q(h_S)$，其余各荷用 $Q$，得这段期望至多
$$
       C2^{N n}g(R)^2 Q^2 E Q(h_S)
                         \le C2^{N n}H(\delta+\theta^{c_0}) F_R .
$$
取 $n$ 为 $\log_2(1/(\delta+\theta^{c_0}))$ 的充分小正倍数向下取整，若 $n>J$ 则全部层用前段估计。和式中的小量不小时只用 (2) 末式。得到 (2) 首式。

## 切面边带与小格

切面数和条件密度给任一边长 $s$ 盒被至少一个切面碰到的概率至多 $B^2s/R$。逐组与补表用 (2) 末式，合并时混合损失至多相应组与全体补表的损失，因而 $E\Delta Q\le CB^3 F_R$。对直径 $r_{j+1}<D\le r_j$ 的三标，跨组概率至多 $CB^2 2^{-j}$。最小层 $D=1$ 用同式，三站全重时无贡献。因此 $E A^\times(\xi)\le CB^2 F_R$，证得 (1) 首式。

取 $0<\lambda,\delta,\varepsilon<1/100$，$\varepsilon\ll\delta$。先删去到各切面的距离至多 $\delta R$ 的站，再用独立均匀平移的边长 $\varepsilon R$ 立方网格，删去到新网格面距离至多 $\lambda\varepsilon R$ 的站。大组标号保留，剩余场记为 $h'$。不把网格小片计作新的大组。此操作使 $\Delta Q$ 的期望绝对改变至多
$$
       CB^N(\delta^c+\theta^c)F_R+
                  C(B/\varepsilon)^N(\lambda^c+\theta^c)F_R .      \tag{4}
$$
确实每次按大组逐个删除，若本次删的是其中 $T$，则改变是该组剩余部分作背景的 $T$ 和其它各组的混合损失。由[切口稿末段](../cosine/seam.md)上盖为 $D_0(h_T,h_{T^c})$，补集在原始整表内取。对第一批 $T$ 用 (2)，参数可取 $H=CB^2$、站概率上盖 $CB^2\delta$；平行移动切面不改变密度上盖。对第二批用 $H=C(B^2+1/\varepsilon)$、站概率上盖 $C\lambda$。大组可按生成次序编号，消失的编号按空集计，总数至多 $2B+1$；某一编号在小盒内区分两站必有相关边界碰盒，所以自适应切分也满足这些界。

把 $A^\times$ 中的 $\xi$ 直接限制到未删站，所得 $\xi'$ 暂不重算。三标损失的期望至多 $C B^N(\delta+\lambda)^{1/2}F_R$，因为同时跨组和受损的概率至多 $CB^2\min(2^{-j},\delta+\lambda)\le CB^2 2^{-j/2}(\delta+\lambda)^{1/2}$。

## 余下小片的展开

将 $h'$ 按大组及小格分成非空小片 $h_a$，令 $\nu=\sum_a\mu_{h_a}$。片数至多 $C\varepsilon^{-3}$，不同小片间距至少 $c\lambda\varepsilon R$，不同大组间距至少 $2\delta R$。令 $H_*=B/(\lambda\varepsilon)$。只要 $CH_*^N\theta\le1$，就有
$$
 \begin{split}
       &\nu\ge\xi',\quad |\nu|\le2 Q,\quad
          E|\nu-\xi'|\le CH_*^N F_R,\\
       &\big|\Delta Q(h')- A^\times(\nu)\big|
           \le C(\varepsilon/\delta)^c A^\times(\nu)
                         +C H_*^N\theta^c g(R)^2Q^3 .              \tag{5}
 \end{split}
$$
第一行的质量上盖由[分离记录 (5)](projection.md)同一乘积证明，使用间距 $\lambda\varepsilon R$ 构造界面。差额的期望对每片用 $Q(h_a)-\xi(\operatorname{supp}h_a)\le D_0(h_a,h_{H\setminus\operatorname{supp}h_a})$，此处下标中的 $H$ 表原始站集。按 (2) 末式及上述平面与小格的击中概率即得。

第二行是[相隔组展开 (1)](../cosine/join.md)对全部小片一次性代入的定量形式。分别在全体小片和各大组计算该稿的三次展开，两者相减只余跨大组项。逐项说明几何常数。

* 条件投影 $Z_a=\pi_a(W_{h_a}-1)$ 的上确界之和至多 $CH_*^N\theta$，替换为 $\pi_a\sigma(\mu_{h_a})$ 的逐项误差至多 $CH_*^N\theta^{1+c}$，用[分离记录 (1)、(4)](projection.md)。若间距不足以取整，直接取自身支撑和该稿 (6) 后的小半径论证。乘积四次及以上的总上盖由阶乘估计给出。均值和 $\ell$ 的分母展开用 $E Z_a=0$、$\ell(Z_a)=Q(h_a)$ 及 $\ell$ 的 $C/g(R)$ 上盖；所有四次余项共至多 $CH_*^N\theta^4/g(R)$。
* 不同三小片的三次项中逐个换线性投影，去掉分隔界面后恰为相应的 $\rho$ 积分，余项至多 $CH_*^N\theta^{3+c}/g(R)$。二小片项沿用原稿先扣去精确二片损失的做法，因而此处无需将单片投影本身近似到二次。
* 余下的二小片项只涉及不同大组。[两团相对式 (2)](../../20261211-tangent-uniqueness/defect/merge.md)与[碰撞幂模](kernel.md)给误差至多相应重复小片三标主项乘 $C(\varepsilon/\delta)^c$，常数与小片总数无关。若 $\varepsilon R<1$，各小片为单站，直接用上节的单站分式，分母改成一的额外误差至多 $C\delta^{-2\beta}\theta^2$ 乘主项，亦可由末项支付。这里 $H_*$ 可上盖 $1/\delta$。

因跨组直径至少 $2\delta R$，由 (5) 第一行有
$$
       E|A^\times(\nu)-A^\times(\xi')|
             \le C\delta^{-2\beta}g(R)^2Q^2 E|\nu-\xi'|
             \le CH_*^{N'}\theta^2 F_R.
$$
因此 (5) 右侧首项在期望下至多
$CB^N(\varepsilon/\delta)^c F_R+CH_*^{N'}\theta^2F_R$，用到了 $E A^\times(\xi')\le CB^2 F_R$。综合 (3)–(5)，全部误差除去 $F_R$ 后由
$$
    CB^N\big[\delta^c+(\varepsilon/\delta)^c\big]
           +C(B/\varepsilon)^N\lambda^c+CH_*^N\theta^c
$$
上盖。将 $\delta=\theta^{v_1},\ \varepsilon=\theta^{v_2},\ \lambda=\theta^{v_3}$，先取 $v_3>0$ 足够小，再取 $v_2>0$ 使 $Nv_2<cv_3/2$ 且 $v_2<v_3$，最后取 $v_1=v_2/2$。增大初始小量条件的 $B$ 幂即可保证乘积展开的所有小量条件。得到 (1)。硬钉逐份有限场截断即可。

## 切线

依[单表传递 (2)–(4)](../tail/cut.md)传递 (1)。现可直接取全格胞近似 $d_S=1$，被积量绝对值按同稿的三标上盖控制。由于到宽度 $r_b$ 的矩形切分总面数和条件密度倍数均至多 $C2^{N d}$，$d=b-a$，对每份确定的组顶场及其分配 $\nu$ 得
$$
      E_a|\Delta Q-A_Z^\times(\nu)|
          \le C2^{N d}\big(\sqrt{K_a}\,|\nu|\big)^c W_a(\nu).
                                                                    \tag{6}
$$
这里 $E_a$ 表给定组顶历史后的条件平均，$K_a,W_a$ 按[一胞稿 (6)](../tail/charge.md)；两侧二点双向可比。格上用于比较的边长可取为 $2r_a S$ 至 $4r_a S$ 间的二幂。没有用 $\theta\to0$ 与格距趋零的共同速度。此式给[跨组估计 (3)](transfer.md)所需的切口输入，剩下的共同近景模板收敛仍无显式速度。
