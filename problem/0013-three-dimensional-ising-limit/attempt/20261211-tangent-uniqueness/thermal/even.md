# 任意偶图样的最优量级与无指定根的双臂

沿用[两端乘积稿](product.md)的全尺度输入及 $P(r,R)$。原格无限自由自旋律记为 $\mu$。令 $U=B_r$，$V=B_{R-1}^c$，$R/r$ 充分大。以 $Z(r,R)$ 表示双副本中至少一枚 $D$ 实簇和一枚 $E$ 实簇都穿过 $U$ 到 $V$ 的环带的概率。路径只取最后离开内壁至首次抵达外壁的部分。定义
$$
 k(r,R)=\sup_{A,B}\left|
             \frac{\mu(A\cap B)}{\mu(A)\mu(B)}-1\right|
$$
其中 $A,B$ 分别读两区的自旋，各有正概率，且至少一个在所属组翻号下不变。则
$$
               \boxed{\quad k(r,R)\asymp Z(r,R)\asymp P(r,R).\quad}       \tag{1}
$$
上界也适用于相应两组的 FK 内边记录，无需单调。具体地，对任意分别支撑两组的可积实函数 $f,g$，其中至少一个为偶，有
$$
              |\operatorname{Cov}(f,g)|\le C P(r,R) E|f| E|g| .    \tag{2}
$$
下界只表示上确界的量级。沿用[偶融合稿 (1)](../fk/fusion.md)，还得到
$$
                 P(r,R)\le C (r/R)^\epsilon q_R/q_r.               \tag{3}
$$

## 由四个体窗控制无根双臂

先证 $Z(r,R)\le C P(r,R)$。固定充分大 $B$，只需考虑 $R\ge B^3r$。半径 $4r$ 和 $R/4$ 的面各用有界枚半径分别为 $c r,c R$ 的小盒覆盖，$c$ 取小常数。若双臂穿越，则在两处对每一个域各有一枚覆盖盒及其二倍盒间的穿越，四个局部穿越可以要求分别属于原来的一对完整跨越簇。

任意指定 $\eta>0$，由[薄簇估计 (2)](../box/thin.md)，除了至多
$$
                     \eta[Z(Br,R)+Z(r,R/B)]
$$
的概率，每枚跨越簇在内、外两处的覆盖盒三倍并集内分别至少有 $\zeta_\eta v_r,\zeta_\eta v_R$ 个站。确实，内处出现薄簇时，给定该三倍盒外记录，保留 $Br$ 至 $R$ 的双臂必要条件。外处同理。小半径取整时，内处可直接使用一站下界。记两处的三倍并集为 $I,O$，则
$$
 \begin{aligned}
 Z(r,R)&\le \eta[Z(Br,R)+Z(r,R/B)]\\
       &\quad +\frac{C_\eta}{v_r^2v_R^2}
                \sum_{i,j\in I,\ x,y\in O}
                       \Pr(i\xleftrightarrow{D}x,\
                                    j\xleftrightarrow{E}y).       \tag{4}
 \end{aligned}
$$
和式逐项由[实路径表示](hit.md)等于相应分离权的四分之一。

若 $|x-y|_\infty$ 是 $R$ 的固定小比例以上，由[分离稿 (1)](separation.md)，该项至多 $C q_R p_{i,j}(R)$。若更近，[两小端比较 (1)](product.md)给出上界 $C p_{i,j}(R)p_{x,y}(R)$。这里重合端点的项直接为零。不论 $x,y$ 的间距，$p_{x,y}(R)\lesssim q_R$ 在所需近端范围都成立。确实用同一完整缓冲内两枚单站臂的反向关联即可。同理把 $p_{i,j}(R)$ 上盖到 $C q_r P(r,R)$。具体若 $|i-j|_\infty\le r/2$，先在 $r$ 上用相反单站臂得到 $p_{i,j}(r)\le C q_r$，再用[准乘 (2)](product.md)；若两点距与 $r$ 可比，则直接用同式和固定倍径比较。因此和式至多 $C v_r^2 v_R^2 P(r,R)$。

由[准乘及固定倍径比较](product.md)，$P(Br,R)+P(r,R/B)\le C_B P(r,R)$。先选定 $B$，再取 $\eta C_B<1/2$，由 (4) 按半径比归纳得 $Z\le C P$。若采用整数取整，固定倍径内的改变仍有统一比较。起始一段的 $P$ 有固定正下界。

## 双副本翻号与平滑

先取有界的 $f,g$ 且均为偶。双副本公式给
$$
       2\operatorname{Cov}(f,g)
             =E[(f(\sigma)-f(\tau))(g(\sigma)-g(\tau))].
$$
给出分区与实键记录。若没有 $D$ 簇跨过两组，翻转触及内组的所有 $D$ 簇的符号，就交换内组两份自旋且不动外组。若没有 $E$ 簇跨过，翻转内组所触的 $E$ 簇，就在内组交换两份自旋并同时改号，偶性保证同样的消去。因此
$$
               |\operatorname{Cov}(f,g)|
                 \le2\|f\|_\infty\|g\|_\infty Z(r,R).
$$
可以先在有限自由宿主作翻号再耗尽，因为 $Z$ 只读有限环带。若只有一项为偶，将另一项先取偶部。

由最近邻 Markov 性，原协方差等于将内函数投影到 $\partial B_{Kr}$，将外函数投影到 $\partial B_{\lfloor R/K\rfloor}$ 后的协方差，$K$ 为大固定整数。各投影的绝对值分别至多 $C E|f|,C E|g|$，这是[任意自旋图样的相对混合](../fk/mixing.md)。投影保持偶性，故
$$
                  k(r,R)\le C Z(Kr,R/K)\le C' P(r,R).
$$
这证明 (2)。FK 部分在固定自旋后分别独立取边，两个条件均值均为偶。外组无限时按条件期望逼近，亦可直接用最近邻 Markov 性。

## 下界

取 $I_1,I_2\subset B_r$ 两枚相距可比于 $r$ 的体窗，各有 $\asymp r^3$ 个站。取 $O_1,O_2\subset V$ 为分别以 $\pm 2R e_1$ 为中心的两枚半径 $R/10$ 的盒。令
$$
    f=v_r^{-2}\sum_{i\in I_1,j\in I_2}\sigma_i\sigma_j,\qquad
    g=v_R^{-2}\sum_{x\in O_1,y\in O_2}\sigma_x\sigma_y .
$$
由两点行和及 Cauchy，两者绝对一阶矩均有常数上界。由[任意分离目标比较](separation.md)和[朝向比较](product.md)，各对的协方差至少 $c q_R q_r P(r,R)$，故 $\operatorname{Cov}(f,g)\ge c P(r,R)$。按定义，$k(r,R)$ 是两组图样模掉整体翻号后的联合密度相对于边际乘积的偏差上确界，因此 $k(r,R)\gtrsim P(r,R)$。对 $k(r/K,KR)\lesssim Z(r,R)$ 用这一结论便有 $Z(r,R)\gtrsim P(r,R)$，当 $r$ 位于一个固定小范围时，可把内窗换到 $B_r$ 中两个点直接用有界函数的翻号上界，外窗先在 $KR$ 取，再往内投影到 $\partial B_R$。这完成 (1)。
