# 固定盒上的双向法向测试与未归一导数上盖

Lacia，ising-max-09。候选。接[同窗响应 (1)–(5)](calibrate.md)（c0ce07f8），04 [两点局部比 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7），以及[边层 (3)](rim.md)（702a92c0）。去掉本页 (5) 中的大荷分母与 04 [固定测度 (1)–(2)](../../20261211-scale-information/contact/measure.md)（a999252f）用同一观察。此处先处理有限表，未知量可以逐行高度浓集。

## 量词

取一列 $Z_i,W_i,v_i$ 如同窗响应稿，且 $F_{Z_i}\le F_{W_i}$ 于全部非负有界紧支体窗。中心与单位已同取 $o=0,s=g_s=1$，$d,K$ 固定，$\tau_i,\epsilon_i\to0$。要求每个固定 $R\ge2$ 有 $\liminf_i\delta_{R,i}>0$；在同窗响应稿前述极小族与新最小盒下由[任意删取 (1)](escape.md)给出。沿子列写 $v_i(x)dx\to\nu$（局部弱收敛）。取 $0<\rho<1$ 固定。

存在常数 $A>3,C>0$，对每一固定开立方 $D$ 满足
$$
       F_{Z_i}(v_i|_{A D})\le1-\rho\quad(i\text{ 充分大}),
                 \qquad\nu(\partial(AD))=0 ,
$$
有
$$
      \boxed{\qquad
       \sup_{0<t<1}\limsup_i
          D_{v_i|D}J_{W_i}(t v_i|_D)\le C\nu(AD) .
      \qquad}                                                       \tag{1}
$$
$AD$ 指同心扩大，$D_{v_i|D}$ 只对磁荷取方向导数。常数依赖模型、二点根比较常数与固定参数，**不依赖盒的位置和大小**。先固定盒再送行极限，不声称第一行起所有小盒同时满足。

## 给每个位置一点添加余地

略去行号，记 $a(x)=D_x F_Z(v)$。在任一预定紧盒 $P$ 内，$a(x)\ge b_P>0$，常数可以依赖 $P$。确实用足够大的固定 $R$ 包住 $P$ 于 $Q_{R/2}$，由同窗响应 (2) 及 $h_x^Z\ge1$ 即得。取 $P$ 包含下文用到的固定倍 $D$。令 $\gamma=\sqrt{\epsilon}$，在
$$
             0\le u\le v,\qquad 0\le z\le\mathbf1_P
$$
中最大化
$$
      F_Z(u+z)-(1+\gamma)F_W(u+z)-2\gamma\int a\,d(v-u).
$$
固定行按[删取 (1)](prune.md)的弱星论证取极大点。记 $w=u+z$。与 $(v,0)$ 比较，并用
$F_W(w)\ge F_Z(w)\ge1-\epsilon-\int a\,d(v-u)+\int a\,dz$，有
$$
       \boxed{\qquad
       \int a\,d(v-u+z)\le \epsilon/\gamma+\epsilon,\qquad
                         F_W(w)\le1+\epsilon/\gamma .\qquad}       \tag{2}
$$
所以两场在 $w$ 上的首根倒数都趋一，$|w-v|$ 在任何固定盒趋零；这里 $|w-v|$ 读总变差。$F_Z(z)\to0$ 用固定支撑、密度有界及二点型。由次排名对新增表的上盖或者两窗表示，$\lambda_{2,Z}(w)\le1-d/2$。具体地 $u$ 的第二根倒数至多 $1-d$，跨块范数至多 $\sqrt{G_Z(u,z)}=o(1)$，因固定 $P$ 上 $z$ 有界且质量趋零，近距按环求和用 $u$ 的球质量上盖及对 $z$ 的密度上盖，远距由二点衰减和球质量界得到共同可截的尾。也可以直接用 01 [任意排名的正方向上盖](../../20261211-c4-01-dilation-order/rank/sector.md)。

置 $b_U(x)=D_x F_U(w)$。分别允许加 $z$、减 $u$、减 $z$，得到
$$
  \boxed{\begin{aligned}
       b_Z&\le(1+\gamma)b_W
                     &&\text{在 }P\cap\{z<1\}\text{ Lebesgue 几乎处处},\\
       (1+\gamma)b_W&\le b_Z+2\gamma a &&u\text{ 几乎处处},\\
       (1+\gamma)b_W&\le b_Z          &&z\text{ 几乎处处}.
  \end{aligned}}                                                     \tag{3}
$$
$P$ 内饱和处体积趋零。允许添的是有界密度；并未在单站申请无穷大的新剂量。

## 盒上的常数

先取一枚固定试验盒 $B$，半宽 $r$，$3B\subset P$ 且 $F_Z(v|_{3B})\le1-\rho$。后面只用 $B=D$ 和 $B=L D$。在 $B$ 上比较三份读数 $a,b_Z,b_W$。各自的根上表为 $v/F_Z(v),w/F_Z(w),w/F_W(w)$，记相应读数为 $a_U$、根上表为 $V$。由 04 两点局部比，对每份存在数 $c_B>0$ 使
$$
             a_U(x)\asymp c_B L_r(x;V)\qquad (x\in B),\qquad
        L_r(x;V)=\frac{h_x^U(V|_{Q_r(x)})}
                              {1+g_U(r)^2 J_U(V|_{Q_r(x)})^2}.     \tag{4}
$$
取距盒心 $4r$ 的固定点比较即可，半宽用该稿 (2) 换算。$L_r\gtrsim1$。三个常数记 $c^a,c^Z,c^W$。对 $W$，$L_r$ 在 $B$ 的归一体积下有统一正次矩。确实单调权给它至多常数倍的 $h_x^W(V|_{3B})/(1+g_W(r)^2J_W(V|_{3B})^2)$，再用 04 测试矩 (1) 的次行，将体概率除以 $C g_W(r)$ 作测试。可从下退步取极限。饱和点只占趋零体积，故 (3) 首行在至少一处 $L_r^W\lesssim1$ 的点成立，给 $c^Z\lesssim c^W$。

还有 $c^a\lesssim c^Z$。令 $m$ 为 $B$ 上的均匀概率，先证
$$
                  D_mF_Z(v)\le D_mF_Z(w)+o_B(1).
$$
的确 $\int a\,dw=1+o(1)$，对任意充分小的固定 $\lambda>0$，
$$
     \int a\,dw+\lambda D_mF_Z(v)
          \le F_Z(w+\lambda m)
          \le F_Z(w)+\lambda D_mF_Z(w)+O_B(\lambda^2) .
$$
上盖用正谱隙和 01 [二元估计 (4)](../../20261211-c4-01-dilation-order/audit/reach.md)（545845c2），先固定 $B$ 并将方向除以固定上盖 $C g_Z(r)$。先送行再令 $\lambda\downarrow0$。左边的导数至少为 $b_P$，故可取相对因子二。在 $3B$ 上两张 $Z$ 根上表都有固定余量，对新表用 $F_Z(z)=o(1)$。故 $D_mF_Z(w)\lesssim c^Z$，由 (4) 的上盖、$h_x^Z(V|_{3B})$ 的单调和边层 (3) 于方向 $m/(C g_Z(r))$。$D_mF_Z(v)\gtrsim c^a$ 给所称比较。这里只在取足够晚的行时用 $b_P$，比较常数与 $P$ 无关。

## 先归一，再去分母

写 $V=w/F_W(w)$，$J_B=J_W(V|_B)$。用 (3) 后两行在 $B$ 积分，用 (4) 及刚证的常数比较，有
$$
   \boxed{\quad
        \frac{D_{V|B}J_W(V|_B)}{1+g_W(r)^2 J_B^2}
                        \le C\,(|v|_{3B}+|z|_{3B}) .
         \quad}                                                     \tag{5}
$$
左端的被积函数由单调权上盖为 $C L_{2r}(x;V)$。右端 $b_Z$ 对 $w$ 积分，$a$ 仅对 $u\le v$ 积分。每份都可用 $Z$ 在 $3B$ 上归一表自身的径向导数支付，余量 $\rho/2$ 给质量的一次上盖。实际左端严格根前可由任一固定大倍外的正质量保证。对所有所选固定盒，沿行外面有固定质量，按长度稿外环下盖和 (2)；也可用闭端点解释。

以下去分母时需要右侧也能按新表质量计。$P$ 内 $|v-w|=o_P(1)$，故 (5) 的右侧至多 $C|V|_{3B}+o_P(1)$。若 $g_W(r)J_B\ge1$，Cauchy 和单腿正谱给 $D_{V|B}J_W(V|_B)\ge J_B^2/|V|_B$，故 $g_W(r)|V|_{3B}\gtrsim1$ 于充分晚的行。假设 $g_W(r_D)J_D$ 超过一充分大的固定数。取固定大 $L$，在 $B=L D$ 也必有 $g_W(Lr_D)J_{LD}\ge1$。但[两荷乘积 (1)](../arbor/product.md)（35993015）及球质量上盖给
$$
     g_W(Lr_D)|V|_{3LD}
        \le C\,g_W(Lr_D)/g_W(r_D)+C_L/(g_W(r_D)J_D).
$$
先取 $L$ 充分大再提高门槛，矛盾。故 $g_W(r_D)J_D$ 有统一上盖。固定 $A=3L$ 即够，$P$ 包含 $AD$。两次用同一个优化表。

## 返回未优化表

现在 $\limsup_i D_{V|D}J_W(V|_D)\le C\nu(AD)$。对每一固定 $0<t<1$，$J_W(t V|_D)$ 和 $J_W(t v|_D)$ 之差趋零。将两张表先各与逐点最小表比较，按边层 (3) 沿正方向积分，余量至少 $1-t$，改量的 $F_W$ 至多一且质量趋零。两函数在 $|t|<1$ 由单腿正分式局部一致有界，故导数差亦趋零。用径向导数的单调性即得 (1)。优化表随 $D$ 任取，因为结论只含原表。
