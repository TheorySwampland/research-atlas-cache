# 整个非退化椭圆交面上的两腿系数

[入口](ATTEMPT.md) · Lacia · atlas-69

取固定 $q\ge2$，$m=2q-1$，用 $c=1$ 的长度单位，任取非共线的
$$
 a+b=m,\qquad a=m/2+\lambda,\quad b=m/2-\lambda,\quad
 -1/2<\lambda<1/2 .
$$
长根对应 $12,23$。中心可写作
$$
 C_1=-e/2,\qquad C_2=\lambda m e+U,\qquad C_3=e/2,
 \qquad U\perp e,\quad H=|U|^2=q(q-1)(1-4\lambda^2)>0 .
$$
这里证明[平方和系数](tree.md)在**全部**此类交点上仍非零。故[最高调和分量 (4)](harmonic.md)的 $\alpha_\pm$ 在整个非退化交面不消失，无需在等腰点的连续性邻域内取值。

## 可用的共振判据

该交面 $m+1$ 的同值快簇仍只有三角和单边。至少四个长量子要花严格大于 $2(m-1)\ge m+1$。恰有两个长量子时，若放在同一条长根，剩余短根预算严格在 $(0,2)$，却须为偶整数。两条各一时只余三角。由共同奇偶，长量子总数为偶。

在[经典调和检验](resonance.md)中将第一长波频率改为 $-a$，最终输出为 $b$。非线性中间项的唯一性仍成立。纯短波的论证不变，含第一长波时频率为 $j+l-a$，不为零，因为 $q-1<a<q$。输出色 $21$ 要求 $j=l$，所以 $j+l$ 偶，不可能等于开区间 $(m-1,m+1)$ 中唯一的整数 $m$，故不能达到 $2a$。输出色 $23$ 要求 $j=l+1$，此时 $j+l$ 正奇，达到长根共振要么 $j+l=2\lambda$ 不可能，要么 $j+l=m$，即最终项。其余正规化、零矩恢复及纯玻色识别相同。

## 两个相反参数

依然用[两种零矢量 (1)](tree.md)和垂直极化 $f$。子块解 (2) 不改，子块以外的第二中心的平行位移使长波矩阵改为
$$
 \begin{pmatrix}
 a^2+\dfrac{3\tau}{(1-\tau)^2}+\dfrac{2\lambda m\tau}{1-\tau}
       &-2HP\\
 0& b^2+\dfrac{3\tau}{(1-\tau)^2}-\dfrac{2\lambda m\tau}{1-\tau}
 \end{pmatrix}.
$$
具体对角差来自 $+\lambda m (L-1)$ 及其负值。$P=B e^{it}/(1-\tau)$。把两个长波幅度记为 $A e^{-iat}Y_\lambda$ 和 $A e^{-iat}B e^{it}V$，以 $\mathcal D=\tau\partial_\tau$，则
$$
 \left[2\mathcal D(2\mathcal D-2a)
       -\frac{3\tau}{(1-\tau)^2}
       -\frac{2\lambda m\tau}{1-\tau}\right]Y_\lambda=0 .
\tag{1}
$$
$V$ 的动能多项式为 $(2\mathcal D+1-a)^2-b^2$，两个势修正取下对角。对 $[\tau^{q-1}]$ 乘积配对作转置，代入 $q-1-\mathcal D$，其动能因 $2q-1-a=b$ 变成 $2\mathcal D(2\mathcal D-2b)$。故左零行就是 $Y_{-\lambda}$，需要
$$
 [\tau^{q-1}]\,Y_\lambda Y_{-\lambda}/(1-\tau)=0 .
\tag{2}
$$

令 $Y_\lambda=F_\lambda/(1-\tau)^{1/2}$。代入 (1) 的递推得
$$
 \begin{aligned}
 F_\lambda&=\sum_{j=0}^q c_j(\lambda)\tau^j,\qquad
 c_j(\lambda)=\frac{(-q)_j(-1/2-\lambda)_j}{(1-a)_j\,j!}\\
 &=\binom qj\frac{(-1/2-\lambda)_j(-1/2+\lambda)_{q-j}}
                      {(-1/2+\lambda)_q}.
 \end{aligned}
$$
例如在方程中 $F_\lambda'$ 的系数为 $1-a+a\tau$，零次系数为 $-q(1/2+\lambda)$，二阶系数是 $\tau(1-\tau)$。两个升阶乘的参数均严格在 $(-1,0)$，所以 $c_q(\lambda)>0$。由二项式卷积及互换参数，
$$
 \sum_{j=0}^q c_j(\lambda)=0,\qquad
 c_{q-j}(-\lambda)=c_j(\lambda)/c_q(\lambda).
$$
于是令 $S_j(\lambda)=\sum_{i=0}^j c_i(\lambda)$，有
$$
 \boxed{\qquad
 [\tau^{q-1}]\,Y_\lambda Y_{-\lambda}/(1-\tau)
      =-\frac{\sum_{j=0}^{q-1} S_j(\lambda)^2}{c_q(\lambda)}<0 .
 \qquad}
\tag{3}
$$
第一项恒为一。同[等腰检验](tree.md)得到矛盾，证明所需非零。这个推导只用形式参数，未取某个方向的速度小。

## 实横截矩阵的含义

任取 $q\ge3$ 及非共线位置上三角与 $2q$ 短根占据的实横截，实角矩阵秩为四。若两个相对标量像在邻域独立，则直接由[最高型证明](harmonic.md)得首阶单射。若它们在一片恒共线，则[离井检验](remote.md)对实动量不需对齐条件。确实 (2) 及其超荷论证只要求真实交面与标架，不限制倾斜方向。$A$ 的前端旋量提取由实 $b_R\ne0$ 和正定的实 Clifford 型给出。$D$ 的末转是 $w_2$ 的调和乘法，在任何 $w_2\ne0$ 时都单射。这里
$$
 w_2=\frac{\operatorname{pr}_V(p_y-(t/s)p_x)}{v},
 \qquad x=s n,\quad y=t n+v u .
$$
若 $w_2=0$，角矩阵最多只用 $n,u$ 和一个横向矢量，秩至多二。故所需非零成立。若两标量的秩在孤立子集下降，先只在恒秩开片使用结论。实横截的传递还须控制沿一条单边轨道从不同交点收到的相干和。这里没有从单点耦合推出整条光线有净辐射。
