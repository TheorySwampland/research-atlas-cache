# 相交整面的最大相关严格小于一

本文讨论固定三维最近邻单位耦合临界零场无限自由态。只用[下列已有估计](#输入)作候选前提，不用伸缩律。$\operatorname{Cov}$ 表这个态的协方差，在给出其它自旋后写 $\Gamma$。点写作 $w=(x,y,z)$，$\ell$ 是 $y$ 轴，$d(w)=\max(|x|,|z|)$。

## 结论

取 $0<c\le1$，设
$$
     V=\{|z|\ge c|x|\},\qquad
     U=\{ |z|\le c_0|x|,\ x\ne0\}.
$$
有只依赖 $c$ 及模型的 $0<c_0<c$、$\rho<1$，使任意两份平方可积读数 $F,G$，分别读 $U,V$ 内全部自旋，都有
$$
 \boxed{\quad |\operatorname{Cov}(F,G)|
           \le \rho \sqrt{\operatorname{Var}F\,\operatorname{Var}G} .\quad}       \tag{1}
$$
取 $c=1$ 特别得到 $z=0$ 面去掉公共线以后与整张 $x=0$ 面的结论。格点上两张面都保留公共线时，公共线上单站就使相关系数为一。

更强地，取 $0<\gamma<2a-1$，其中 $a>1/2$ 为滑动磁幂。$F$ 是 $U$ 上任意有限支撑递增函数，$V_0$ 是 $V$ 的任意有限子集。置
$$
 \begin{split}
 h(w)&=\operatorname{Cov}(F,\sigma_w),\\
 k(w)&=E\operatorname{Cov}(F,\sigma_w\mid\sigma_{V_0}),\qquad
 \|h\|_\gamma=\sup_w(1+d(w))^\gamma |h(w)|.
 \end{split}
$$
则 $0\le k\le h$ 且
$$
 \boxed{\qquad \|h\|_\gamma\le C_{c,\gamma}\|k\|_\gamma .\qquad}                 \tag{2}
$$
可先固定一枚合适的 $\gamma$ 来选 $c_0$。以下的 $c_0$ 允许依赖这枚 $\gamma$。证明中也可取 $V_0=V$，所有涉及无限条件的式子按穷尽取极限。

在任一实际磁切线上，任一对夹角至少 $\theta_0>0$ 的整面磁迹满足 (1)，常数只依赖 $\theta_0$ 和模型。还可同时给出经过同一条交线、与第一张面夹角都至少 $\theta_0$ 的任意多张面。两侧的测试可以非线性。小角度下更准确的界见[角度递推](small.md)。

## 输入

以下均沿用各稿的上游与原核验范围。

* [滑动磁幂 (2)](../../rigidity/upper.md) 给 $g_r^2=E[\sigma_0\sigma_{\lfloor r\rfloor e_1}]$ 及 $g_R/g_r\lesssim (r/R)^a$，固定倍率两侧可比。[全尺度正臂](../../REFERENCE.md)给清洁盒中心在固定壁下的条件均值绝对值 $\lesssim g_r$。
* [任意实背景的端点赔率 (3)](../../box/posterior.md) 与[接线比较 (2)](../../fk/mixing.md)给在任意其它记录已固定时，直径 $O(s)$ 的一组与距它 $L\gg s$ 的一组的双向对数密度误差至多 $C g_L/g_s$。固定尺度比、间距为正比例时有常数上盖。
* c4-05 的[清洁中转 (2)、(5)](../../../20261211-ising-c4-05/relay.md)与[贴壁 (1)、(3)](../../../20261211-ising-c4-05/wall.md)。后者用严格自由壁臂。下节明确这里的局部几何。前者可对任意外递增函数使用，特别给出 $h$ 在没有 $F$ 记录的完整盒内的 Harnack 比较。

在铁磁图上，任意给定记录 $\mathcal D$ 后，条件 FKG 对余下递增读数适用，条件期望是记录的递增函数。故对两个递增读数 $F,H$，$E\operatorname{Cov}(F,H\mid\mathcal D)$ 非负，随 $\mathcal D$ 增大而非增。下文多次在给定一部分记录后的律上使用同一条性质。有限图论证可用自由耗尽传递到原态，或直接用给定有限盒外自旋的 Gibbs 核。

## 壁上一站与干净内点

固定一些站后，取余域内靠壁的一站 $e$。允许把固定站中某一枚的取值连续插值到 $[-1,1]$，表示给各邻站相应实场。对距 $e$ 的最大范数为 $s$ 的余域壁取全正、全负，所得 $\sigma_e$ 条件均值差记 $a_e(s)$。它只由半径 $s$ 的局部图与背景决定。若该邻域内余域是一张平壁的内侧、两三张坐标平壁的共同内侧，或一枚方管的外侧再和一张垂直于管轴的平壁内侧相交，且 $s$ 是各个有关宽度的充分小的固定倍，则在离 $e$ 约 $s$、离所有壁至少 $c_*s$ 的干净内点 $v$ 有
$$
                 \Gamma(\sigma_e,\sigma_v)\gtrsim g_s a_e(s).                  \tag{3}
$$
若有一列固定步数的内区 Harnack 盒将 $v$ 接到更远的内点，仍可将左边的 $v$ 换成该点，常数另依赖步数和余量。

说明由[贴壁稿](../../../20261211-ising-c4-05/wall.md)使用 (3) 的范围。计算 $a_e(s)$ 时，其递推证明只需半径 $O(s)$ 内的壁形。凸直角对应半环的外棱或外角。方管外侧遇端壁时，以端壁为底，管的方角就是半环的内立方竖棱，取小于管宽充分小固定倍的邻域。只有管壁时将半环底面放远。离平行支持面太近的试验壁半径仍按该稿 (3) 前的选法避开。内点链只需这些邻域中的固定比例余量。该稿 (3) 的窄条损失来自逐级传递的总变差，容许距离 $O(s)$ 以外域形任意，因中途可以先给出一张完整局部壁。其后[中转 (5)](../../../20261211-ising-c4-05/relay.md)同样只用清洁内盒和局部路径。因此在当前余域的实际协方差上直接做该稿 (3) 后的吸收归纳即得 (3)，不用把整图的协方差和标准半环协方差等同。

另有一条上盖。若 $w$ 距 $e$ 至少 $L$、有半宽 $\eta L$ 的清洁盒，$s\ll L$，则
$$
           \Gamma(\sigma_e,\sigma_w)
                   \le C_\eta\,a_e(s)\,g_L\,g_L/g_s .                         \tag{4}
$$
给出 $e$ 处半径 $s$ 的壁，两站条件独立。$e$ 侧预测振幅至多 $a_e(s)$。在 $w$ 处先以半径 $\eta L/4$ 的清洁盒壁预测换掉单站，付出 $C_\eta g_L$。给定第一张壁时这份预测的均值振幅用端点赔率再付 $C_\eta g_L/g_s$。若 $s,L$ 仅有固定倍的缓冲，最后的因子换成常数即可。

在任一给定记录的条件均值中翻正记录站 $i$，对不在记录内的 $\sigma_w$，所得增量恰为
$$
    \beta_c\int_{-1}^1\sum_{e\sim i,\ e\text{ 在余域}}
                           \Gamma_u(\sigma_e,\sigma_w)\,du .                   \tag{5}
$$
下标表示该站插值到 $u$ 时的实场。式 (3)–(4) 均可在此积分内使用。

## 先扣外壁，再扣交线附近

令 $M=\|h\|_\gamma,\ K=\|k\|_\gamma$。二者有限，因 $F$ 有限支撑，远处令磁点先投至自己的清洁盒壁，再用端点赔率，得 $h(w)\lesssim_F (1+|w|)^{-2a}$。

先考虑
$$
      |x|\asymp r,\qquad |z|\asymp r,\qquad y=0,\qquad r\gg1 .                 \tag{6}
$$
这里两个下盖常数都可依赖 $c$，而上盖取不超过 $2$。稍后给出从一般点移到这里的方法。取充分大 $A$、充分小 $\epsilon>0$，置 $R=\lfloor Ar\rfloor,\ t=\lfloor\epsilon r\rfloor$，先要求 $t$ 足够大。外记录 $O$ 为 $|w|_\infty\ge R$ 的所有自旋，内记录 $T$ 为开盒内全部 $d(w)\le t$ 的站。给定 $O,T$ 后余域为
$$
             S=\{|w|_\infty<R,\ d(w)>t\}.
$$
全协方差给出
$$
 \begin{split}
 h(w)={}&\operatorname{Cov}(F,E[\sigma_w\mid O])\\
        &+E\operatorname{Cov}(F,E[\sigma_w\mid O,T]\mid O)
          +E\operatorname{Cov}(F,\sigma_w\mid O,T).                             \tag{7}
 \end{split}
$$

第一项至多 $C M R^{-\gamma}$，$C$ 与 $A,\epsilon$ 无关。取 $v=(\lfloor R/2\rfloor,0,0)$。外壁任一站翻正时，$E[\sigma_w\mid O]$ 的增量至多 $C$ 倍 $E[\sigma_v\mid O]$ 的增量。由 (5) 对同一外壁内邻站在清洁内域以固定步数 Harnack 比较 $w,v$ 即可。故两者的相应差递增，用 FKG，再去掉外壁条件得到上盖。

第二项至多
$$
                  C_c A M r^{-\gamma}\epsilon^{\,2a-1-\gamma}.                \tag{8}
$$
固定 $O$。将方管分成沿 $y$ 长约 $t$ 的 $O(R/t)$ 个管段。每段取固定数目位于 $S$、距所有壁至少 $c' t$ 且 $d(v)\asymp t$ 的内点，记总表为 $\mathcal Z$。可在各侧将管壁向外平移 $t/8$，沿两维作步长 $t/32$ 的网格，在端壁旁向内留 $t/8$ 余量，方角每侧均保留。对每一管壁站 $i$ 的余域邻站 $e$，取 $s=\lfloor c_1 t\rfloor$，$c_1>0$ 充分小固定。由 (3) 并在该管段内走固定步数清洁链，可在表中找 $v$ 使 $\Gamma(\sigma_e,\sigma_v)\gtrsim a_e(s)g_t$。链可先朝外走，再向端壁内侧走，局部绕过方角。反之 (6) 的 $w$ 有尺度为 $r$ 的干净内盒，按 (4) 其协方差至多 $C_c a_e(s)g_r^2/g_t$。两处均在同一壁记录及插值场下。由 (5) 知在 $T$ 的每个递增单站差上有
$$
     \nabla_i E[\sigma_w\mid O,T]
       \le C_c (g_r/g_t)^2
                  \sum_{v\in\mathcal Z}\nabla_i E[\sigma_v\mid O,T].
$$
用给定 $O$ 后的 FKG，右侧各配对去掉条件后分别至多 $h(v)\le C M t^{-\gamma}$。以 $|\mathcal Z|\lesssim R/t$ 及 $g_r/g_t\lesssim(t/r)^a$ 求和，得到 (8)。这里需要的是 $2a>1$，以抵消沿交线的管段数目。

## 余域内再固定另一份记录

选择 $0<\eta< c/100$，令 $l=\lfloor\eta t\rfloor$，在 $S$ 中取
$$
             I=\{ |z|\le l\}\cap S,\qquad B=V_0\cap S .
$$
取 $c_0$ 足够小使 $c_0R\le l$，则给定 $O,T$ 后 $F$ 只读 $I$。$I$ 有 $|x|>t$，与 $B$ 相隔至少 $c' t$。固定 $O,T$，以 $\nu$ 表 $I$ 的自旋表 $p$ 的边际，以 $\nu_b$ 表给定 $B=b$ 后的同一边际，$r_b=d\nu_b/d\nu$。定义
$$
    f(p)=E[\sigma_w\mid O,T,p],\qquad
    f_v^b(p)=E[\sigma_v\mid O,T,p,b].
$$
取四枚点 $v=(\pm 3t,0,\pm \lfloor ct/4\rfloor)$，所有符号组合组成 $\mathcal Z_*$。则
$$
 \begin{split}
    &C^{-1}\le r_b\le C,\qquad \|f\|_\infty\le C g_r,\\
    &|\nabla_i f|+g_r|\nabla_i r_b|
                 \le C\sum_{v\in\mathcal Z_*}\nabla_i f_v^b
                       \qquad(i\in I).                                      \tag{9}
 \end{split}
$$
这里 $C$ 可以依赖 $A,\epsilon,c$，不随 $r$、记录或 $V_0$ 改变。首个界由端点赔率，第二个由 $w$ 的清洁盒。$w$ 可以在 $B$ 中。

详细核对差分。给定整块 $I$，只需处理 $i$ 邻接 $S\setminus I$ 的情形。这些 $i$ 位于 $z=\pm l$，相应邻站 $e$ 在 $z=\pm(l+1)$。取 $s=\lfloor c_2 t\rfloor$，$c_2$ 充分小，远小于 $c,\eta$。$e$ 近处余域是直角几何。在 $Q_{10s}(e)$ 内没有 $B$，故 $a_e(s)$ 对是否固定 $B$ 和取何 $b$ 完全相同。在未固定 $B$ 时应用 (4) 和 (5)，给出 $|\nabla_i f|\le C g_r\int_{-1}^1\sum_e a_e(s)\,du$。另一方面 $r_b(p)$ 是 $P(B=b\mid O,T,p)/P(B=b\mid O,T)$。其对数插值导数是 $\beta_c$ 乘各邻站 $e$ 在固定与不固定 $b$ 时的条件磁化差之和。该差至多 $a_e(s)$，因为给出近壁后 $B$ 的作用已被隔开。用 $r_b$ 两侧界即得所需上盖。

固定 $b$ 时，每枚这样的 $e$ 在 (3) 中的干净点可走到与 $x,z$ 同号的那枚 $v$。具体保持 $|x|>t,\ |z|>l$，先为内、外壁及 $y$ 端墙留出 $O(s)$ 的余量，把 $|z|$ 放到 $ct/4$ 附近，再沿 $y$ 和 $x$ 移动到 $v$，全程与 $B$ 留固定倍 $s$ 的间隔。沿途可以只用 $|z|<c|x|$ 这一侧。固定步数 Harnack、(3) 和 (5) 给出右侧的下盖 $c' g_r\int_{-1}^1\sum_e a_e(s)\,du$。这证得 (9)。这里特意给定**整块** $I$，避开了任意形状的 $F$ 支撑可能在壁上留下的小孔。

由 (9)，对每个 $b$，
$$
          C\sum_{v\in\mathcal Z_*} f_v^b
                    - (f-\nu f)/r_b
                   \quad\text{在 }p\text{ 上递增}.
$$
在 $\nu_b$ 下用 FKG 得
$$
 \begin{split}
    \operatorname{Cov}(F,\sigma_w\mid O,T)
       &=\operatorname{Cov}_{\nu_b}\big(F,(f-\nu f)/r_b\big)\\
       &\le C\sum_{v\in\mathcal Z_*}
                          \operatorname{Cov}(F,\sigma_v\mid O,T,B=b).
 \end{split}                                                                     \tag{10}
$$
第一行精确，因 $\nu_b[(f-\nu f)/r_b]=0$。这与 c4-05 [半环内的比较 (4)–(5)](../../../20261211-ising-c4-05/annulus.md) 使用同一个有序差分办法。对 $O,T,b$ 平均后，右边每一项至多 $k(v)$，因为全部给出的资料包含 $V_0$。于是 (7) 末项至多 $C_{A,\epsilon,c} K r^{-\gamma}$。没有使用两个记录之间未经条件化的 FKG 来比较相减后的有号项。

## 选择尺度及小半径

对任意 $w$，先沿 $\ell$ 平移到 $y=0$，令 $r=d(w)$。当 $r$ 大、(6) 尚不满足时按以下办法调整。

* $|z|\ge r/2$ 而 $|x|$ 太小时，$w$ 距 $U$ 至少 $c'r$。用清洁中转的 Harnack 将 $h(w)$ 上盖到某枚满足 (6) 的点的固定倍。可向 $|x|=r/2$ 移动。
* $|x|=r$ 而 $|z|$ 太小时，先写 $h(w)=k(w)+\operatorname{Cov}(\bar F,\sigma_w)$，其中 $\bar F=E[F\mid\sigma_{V_0}]$ 递增。后一项可沿清洁盒移到 $|z|=cr/4$ 附近，取上盖时再用 $\operatorname{Cov}(\bar F,\sigma_{w'})\le h(w')$。这里 $w$ 至 $w'$ 始终距 $V_0$ 至少 $c'r$。

例如 (6) 的下限统一取 $c/10$ 即可，移动代价只依赖 $c$。因此对 $r\ge r_0(A,\epsilon,c)$，由 (7)–(10) 有
$$
  (1+r)^\gamma h(w)\le C_c\big(A^{-\gamma}
           + A\epsilon^{2a-1-\gamma}\big)M+C_{A,\epsilon,c}K .                      \tag{11}
$$
先选大 $A$ 再选小 $\epsilon$，使 $M$ 的系数小于 $1/2$，然后确定 $r_0$ 及足够小的 $c_0$。取整可以要求 $c_0\le\eta\epsilon/(4A)$。

对 $0\le r<r_0$，只给外记录 $O$，取 $R$ 为所有这些半径共同的充分大常数。外项仍由第一项论证上盖到 $C M R^{-\gamma}$，可使乘 $(1+r_0)^\gamma$ 后小于 $M/2$。内部直接取 $I=U\cap\{|w|_\infty<R\},\ B=V_0\cap\{|w|_\infty<R\}$。两者不交。给出 $O$ 后内部有限图每张表的条件概率有仅依赖 $R$ 的严格正下界。故 $(f-\nu f)/r_b$ 的每个单站差绝对值至多 $C_R$。用所有 $v\in I$ 的 $\sigma_v$ 作 (10) 的比较函数，各自单站差为二。于是内项至多 $C_R K$，包括 $w\in I$ 或 $w\in B$ 的情形。取全局上确界，吸收 $M/2$，证明 (2)。

## 从非负磁响应到任意二次读数

取有限 $U_0\subset U,\ V_0\subset V$。两组条件期望的来回算子 $L=\Pi_{U_0}\Pi_{V_0}$ 在第一组的中心化二次空间上正自伴，最大特征值是最大相关的平方 $\lambda^2$。若它非零，可取递增的中心化特征函数 $F$。事实上有限自旋表上递增函数张成全部函数，任选对最高特征空间有非零投影的中心化递增函数，取 $\lambda^{-2n}L^n$ 的极限，保序性使所得非零向量仍递增。

有 $\|h\|_\gamma>0$，因为某个严格正单站差结合有限能与条件 FKG 给正协方差。对任何 $w$，
$$
 \operatorname{Cov}(\Pi_{V_0}F,\sigma_w)
       \ge \operatorname{Cov}(\Pi_{U_0}\Pi_{V_0}F,\sigma_w)
       =\lambda^2 h(w).
$$
故 $0\le k(w)\le (1-\lambda^2)h(w)$。由 (2) 得 $1\le C_{c,\gamma}(1-\lambda^2)$。两组各自穷尽，二次鞅收敛给 (1)。

## 到连续磁切线

先取支在两开扇区内部的有界连续体柱函数。原格上的 (1) 由联合收敛传递，二次稠密性处理任意函数。坐标作同一转动时使用切线的欧氏对称。任一经过 $\ell$ 的平面在离开交线的紧片上可用所在扇区内部的体窗从一侧逼近，见[片迹](../../fk/trace.md)与[锐面稿](../../fk/sharp.md)。去掉宽度趋零的交线邻带时任一固定紧支面磁窗的二次误差趋零，因为面二点有局部可积分上盖 $C|x-y|^{-2b}$，$b<3/4$。由柱函数及二次闭包得到整张面上的声明。第二组可以包括任意多张这样的面，选择 $c$ 严格小于各面相对第一面的最小斜率即可。

特别地，任意两张相交平面上的全部资料的公共事件平凡。对两组中心化二次空间交替作条件期望，一次从一组换到另一组即将范数乘以不超过 $\rho$。这是对一枚切线所有读数的估计，没有假定两种格宽的面迹已经对应。
