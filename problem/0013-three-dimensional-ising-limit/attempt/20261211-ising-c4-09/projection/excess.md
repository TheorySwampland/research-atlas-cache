# 空间分开迫使回填方差严格超过二项方差

Lacia，ising-max-09。候选。用[两片回填 (1)–(3)](corner.md)、[逐枚计数 (1)–(2)](count.md)（170c11ef）、[两枚内标 (2)](inside.md)（fa576d9b）、[分开的两片 (1)](fork.md)（7b8b0f68），04 [二元表示](../../20261211-scale-information/contact/pencil.md#固定虚角上的二元表示)（227ae59a）及[无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。此处真正用到两片之间的空间间距。用交叉块一个矩阵元下盖平方和，保留沿负向共同退步的可积性。

## 严格余量

采用两片回填稿的全部前提。在两侧各自取真格整表 $f=h+k$，$h$ 为内表。两份非负方向 $a_1,a_2$ 有支撑间距固定正下盖，$a_i=t f|_{B_i}$，$a=a_1+a_2$。记
$$
       b_i=\epsilon a_i,\qquad b=b_1+b_2,\quad v=f-b,\quad
       \omega=\frac{D_{b_1}F(f)}{D_b F(f)},\qquad
       u=b_1-\omega b .
$$
$\epsilon$ 在两片回填的充分小正区间。对所有充分晚的行，存在不读行号及 $\epsilon$ 的 $c,C>0$，
$$
 \boxed{\qquad
       c\ \le\
        \frac{D^2_{a_1-\omega a}F(f)}{D_a F(f)}
         =\frac{V-\omega(1-\omega)}{\epsilon}
                                  \ \le\ C .
        \qquad}                                                     \tag{1}
$$
$V$ 为逐枚计数 (1) 中的系数。于是大损失分开的两片上，磁场 $Z,W$ 的两份**超出量**均有正下盖且小侧不大于大侧。本页不声称两者之差有严格符号。

只需取一个足够小的固定 $\epsilon=\epsilon_0$，因为中间比值对 $\epsilon$ 无依赖。以下均如此取，上盖直接用逐枚计数。设 $b_i$ 已包含这个固定因子。

## 真实模型上的负向长度

对 $z\ge0$ 取
$$
        H_z=h-(1+z)b,\qquad f_z=H_z+k=v-z b,\qquad
             0\le z\le Z_t=(2\epsilon_0 t)^{-1}.
$$
在充分晚的行上，$H_z\ge0$，$f_z$ 严格根前。令
$$
       S(H)=\frac{M(H+k)}{M(H)M(k)} .
$$
由两片回填稿得 $S(H_0)\gtrsim\epsilon_0$。继续降低 $H$ 只增大 $S$，因 $q_i(H+k)\ge q_i(H)$。内表上盖和贴壁费用均保持。对 $i\in B_1,\ j\in B_2$，由两枚内标 (2) 和 $p_{ij}(H_z)\lesssim g_{|i-j|}\lesssim1$，
$$
 \begin{aligned}
    0\le\Gamma_{ij}(f_z)
       &=\Gamma_{ij}(H_z)
           +\frac{D_iS\,D_jS}{S^2}-\frac{D_iD_jS}{S}\\
       &\lesssim_{\epsilon_0} h_i(H_z)h_j(H_z).
 \end{aligned}
$$
对 $db_1\,db_2$ 积分再取平方根，用几何平均至多算术平均，得
$$
 \boxed{\qquad
   \int_0^{Z_t}\!\sqrt{\Gamma_{b_1 b_2}(v-z b)}\,dz
         \lesssim_{\epsilon_0}\int_0^{Z_t}D_bJ(h-(1+z)b)\,dz
         \le C_{\epsilon_0}.
       \qquad}                                                     \tag{2}
$$
末步只用 $J(h)$ 有界，$J(H_{Z_t})\ge0$。不把整表磁荷或两个自协方差分别取模。$Z_t\to\infty$ 对这一步重要。

## 一个两维压缩

以 $v$ 为底表，$b_1,b_2$ 为方向，取两片回填稿的二元有限逼近，矩阵 $T=T^*$，令 $P$ 为第一块投影。第一枚本征值在逐行逼近时趋一。可把两份近似方向同乘趋一的数使它恰为一，再传回。写 $l$ 为第一单位向量，$\omega=\|Pl\|^2$ 在逼近上先按该处读，与真实值在逐行逼近后相同。取
$$
        w=\frac{(P-\omega I)l}{\sqrt{\omega(1-\omega)}},
                   \qquad
        d=\langle w,Tw\rangle .
$$
$w$ 与 $l$ 正交且为单位向量。$T$ 在正交补上正端不大于 $1-c_1$，负端模至多 $O(t)$，见两片回填稿。下文所有矩阵等式只在有限逼近上使用，最后逐行取限。

改变剂量为 $b+s u$，方向正倒根由矩阵 $T(I+s(P-\omega I))$ 给出。首根本征值 $\lambda(s)$ 满足 $\lambda(0)=1,\lambda'(0)=0$。解一阶本征向量在正交补上的分量，再代回二阶本征值，得到
$$
       \lambda''(0)=2\omega(1-\omega)
             \left\langle w,T(I-T)_{\perp}^{-1}w\right\rangle.
$$
在真实表上两次微分
$F(v+(b+s u)/\lambda(s))=1$
给 $\lambda''(0)=D^2_uF(f)/D_b F(f)$。由单根和二元整函数带导数收敛，前式传到后式。又 $l/(1-l)\ge l$ 于一切 $l<1$，所以逼近极限中
$$
                d\le D_*:=
             \frac{D_u^2 F(f)}{2\omega(1-\omega)D_bF(f)} .
                                                                    \tag{3}
$$
若逐行的 $d$ 不唯一，只要求每个极限均有此界。

在 $-z$ 处两变量一起平移，矩阵变为 $T_z=T(I+zT)^{-1}$。对每个固定 $z\ge0$ 和充分晚的行有 $I+zT>0$，因负端趋零。用混合对数导数的迹公式，
$$
       \Gamma_{b_1 b_2}(v-zb)=\|P T_z(I-P)\|_{\rm HS}^2
$$
按近似后传递。在左、右各取单位向量 $Pl/\sqrt\omega$ 和 $(I-P)l/\sqrt{1-\omega}$。因 $T_zl=l/(1+z)$，交叉矩阵元恰为
$$
        \sqrt{\omega(1-\omega)}
           \left(\frac1{1+z}-\langle w,T_z w\rangle\right).
$$
函数 $l\mapsto l/(1+zl)$ 在谱段上凹，故 $\langle w,T_z w\rangle\le d/(1+z d)$。即使 $T$ 有少量负谱，此步仍可用。传过逐行逼近，若 $D_*<1$ 则由 (3)
$$
        \boxed{\quad
       \sqrt{\Gamma_{b_1 b_2}(v-zb)}
             \ge \sqrt{\omega(1-\omega)}
                \left(\frac1{1+z}-\frac{D_*}{1+zD_*}\right)
                 \quad}                                           \tag{4}
$$
在任一预定有限正段上对充分晚的行成立。也可对 $z\le Z_t$ 使用，因为 $F(b)\le\epsilon_0 t$ 给严格安全的负端。

## 两份相反的积分

若 $D_*\to0$，由 (4)，(2) 左边在每个 $[0,L]$ 上的下极限至少 $c\log(1+L)$，因为两份首根法向质量均有正下盖。任意大固定 $L$ 违反 (2)。故 $D_*$ 有正下盖，得 (1)。更精确地在 $D_*<1$ 时有
$$
      \sqrt{\omega(1-\omega)}
                 \log\frac{1+Z_t}{1+Z_t D_*}\le C_{\epsilon_0} .
$$
这解释了为什么只用两份方向的同号混合二阶下盖仍不够。单个秩一块也有该下盖，但其负向交叉矩阵元只能按 $1/(1+z)$ 下降，和真实几何给出的积分不相容。
