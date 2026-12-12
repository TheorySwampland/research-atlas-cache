# 首根凸性、坐标角与实背景无零域

本端 ising-c4-09。以下只论任意有限、零场、非负成对耦合 Ising 图。给出 [t13w 重复标记问题](../20261211-scale-rigidity/zero/curvature.md) 的几项等价形式和充分条件。以[后续正虚窗稿](tube.md)为输入时，下列四个等价条件在一般图上均成立。

## 记号

令 $Z(z)=E_0\exp(\sum_i z_i\sigma_i)$，$M(v)=Z(iv)$。对 $v\ge0$，以 $F(v)$ 表 $t\mapsto M(tv)$ 的第一正零点倒数，$F(0)=0$。令
$$
 \mathcal D=\{v\ge0:F(v)<1\},\qquad
 p(v)=-\log M(v),\quad m_i(v)=\partial_i p(v),\quad C(v)=\nabla^2p(v).
$$
这是 $-\log$ 特征函数的 Hessian，亦即虚外场下的截断二点。$\mathcal D$ 相对开，沿坐标向下封闭。确实 [双流删图](../20261211-conformal-locality/choice/magnetic/delete.md) 给 $p$ 的非负系数，沿非负射线到首根前都收敛。后句可由 [Lee–Yang 性质](../20261211-tangent-uniqueness/field/first-zero.md) 得到，亦可只用非负系数级数有限半径处正实奇点定理。故 $m_i,C_{ij}\ge0$；在坐标面先从相对内部逼近。单站首根为 $\pi/2$，故 $\mathcal D\subset [0,\pi/2)^V$。$F$ 正齐次，在闭正锥上连续，由沿射线整函数收敛和实根性，或由分母首根的单调性及下文的坐标边界公式。

固定 $i$，令 $\theta_i(v)=\arctan m_i(v)$。由于 $\sigma_i^2=1$，
$$
 \begin{aligned}
 M(v+t e_i)&= M(v)(\cos t-m_i(v)\sin t),\\
 \theta_i(v+t e_i)&=\theta_i(v)+t
                      &&(v,v+t e_i\in\mathcal D),\\
 r_i(v)&=\sup\{t\ge0:v+t e_i\in\mathcal D\}=\pi/2-\theta_i(v).
 \end{aligned}                                                     \tag{1}
$$
最后一步还要排除这段内出现更早的径向根。若 $0\le s\le1$，则 $m_i(sv)\le m_i(v)$，把首式用于 $sv$ 和 $st$ 即可。

## 四个等价条件

对同一张图，以下四项等价。半正定指所有实向量上的矩阵序，探测向量可有任意符号。

1. $F$ 在非负锥上凸。
2. 每个 $v\in\mathcal D$ 都满足 $C(v)\succeq0$。
3. 每个 $v\in\mathcal D$ 和每个 $i$ 都满足 $\nabla^2\theta_i(v)\succeq0$。
4. 每个 $v\in\mathcal D$ 和每个 $i$ 都满足 $\partial_i C(v)\succeq0$。

第一项等价于 $\mathcal D$ 凸。凸域在 $i$ 方向的上边界为 $\pi/2-\theta_i(v-v_i e_i)$，必为凹函数，且 $\theta_i$ 在 $i$ 方向仅增加线性项，故有第三项。由
$$
       \partial_i C=\nabla^2 m_i=(1+m_i^2)
          [\,\nabla^2\theta_i+2m_i(\nabla\theta_i)(\nabla\theta_i)^T\,]      \tag{2}
$$
得第四项。沿射线积分得到第二项，且有更强的 $C(v)\succeq C(0)$。

反过来，第二项使 $p$ 在完全落于 $\mathcal D$ 的每条线段上凸。任取 $u,v\in\mathcal D$，将 $[u,v]$ 乘 $s$，从零到一连续增大。若首次触边时 $s=s_0\le1$，对 $s<s_0$ 有 $p(s((1-t)u+tv))\le\max(p(u),p(v))$。但在触边位置 $M=0$，趋近时 $p$ 无界，矛盾。

亦可直接用 Schur 补。写 $w=v-v_i e_i,\ \alpha(w)=\theta_i(w)$，并置
$$
       c(w)=p(w)+\log\cos\alpha(w).
$$
则 $p(v)=c(w)-\log\cos(v_i+\alpha(w))$，$C(v)$ 相对于 $ii$ 主块的 Schur 补为
$$
                S_i(v)=\nabla_w^2 c(w)+m_i(v)\nabla_w^2\alpha(w).        \tag{3}
$$
其余坐标固定时，$m_i(v)$ 从 $m_i(w)$ 增至无穷。因而若第二项对所有 $v$ 成立，直接除以 $m_i$ 取极限也给第三项。

若只考察指定站集上的 $F$，这些等价式也对相同站集上的各个主子矩阵成立。不能由限制窗锥的凸性推出探测站集以外的矩阵正性。即使有全图第四项，也尚不能断言每个 Taylor 系数都半正定。

## 实背景与坐标角

下列三项彼此等价，且蕴涵上节的四项。取 $h$ 为**任意实向量**。写 $a_i(z)=\partial_{z_i}Z(z)/Z(z)$。

* 对每个 $v\in\mathcal D$，$Z(h+iv)\ne0$。
* 在 $Z(h+iv)\ne0,\ v\in\mathcal D$ 时，对每一站
  $$
                        \operatorname{Im} a_i(h+iv)\le m_i(v).
                                                                    \tag{4}
  $$
* 对 $v\in\mathcal D$，
  $$
                      |Z(h+iv)|\ge Z(h) M(v).                      \tag{5}
  $$

证明第一项到 (4)。固定 $i$ 和其它坐标，写入实平移 $s$ 后的配分为 $A e^s+B e^{-s}$。若某个系数为零，$a_i=\pm1$。否则取 $-\pi/2<\eta<\pi/2$ 使 $2\eta=\arg(A/B)$，端点已由对任意实 $s$ 非零排除。令 $x=\frac12\log|A/B|$，则 $a_i(h+iv)=\tanh(x+i\eta)$。若 $\eta>\theta_i(v)$，加 $t=\pi/2-\eta<r_i(v)$ 到第 $i$ 个虚坐标，并取 $s=-x$，配分即为零，矛盾。$\eta\le0$ 时虚部非正，否则
$$
          \operatorname{Im}\tanh(x+i\eta)
           =\frac{\sin(2\eta)}{\cosh(2x)+\cos(2\eta)}
           \le\tan\eta\le m_i(v).
$$
沿 $h+itv$ 至首次可能的根之前，将 (4) 乘 $-v_i$ 求和并积分，得 (5)，也排除了提前的根。(5) 直接给第一项。再在 (4) 中置 $h=su$，零点是左边的极大点，二阶导数为 $-u^T(\partial_i C)(v)u$，得到上节第四项。

若把无零条件加强为 $|\Im z|\le v\in\mathcal D$ 下无零，(4) 对应加强为 $|\operatorname{Im}a_i(h+iw)|\le m_i(v)$ 对所有 $|w|\le v$，(5) 右边不变而左边改为 $|Z(h+iw)|$。证明中分别把第 $i$ 个虚坐标往两侧加量 $t<r_i(v)$，绝对值仍由 $v+t e_i$ 上盖。

## 树与三枚活动站

在任意有限树上，上述加强版无零域成立。在根朝向的树上，令每个子树送出的量为
$$
           L_j=z_j+\sum_{k\to j} T_{jk}(L_k),\qquad
            T_{jk}(w)=\operatorname{atanh}(\tanh J_{jk}\tanh w).
$$
在 $|\operatorname{Im} w|<\pi/2$ 上取从实轴延拓的分支，可由 $\tfrac12\log(\cosh(w+J_{jk})/\cosh(w-J_{jk}))$ 定义。对 $\tau=\tanh J$，
$$
  |\operatorname{Im}T(x+iy)|\le\arctan(\tau\tan |y|),\qquad |y|<\pi/2 .
$$
确实 $\arg\cosh(x+i|y|)=\arctan(\tanh x\tan |y|)$ 对 $x$ 的导数是偶函数且随 $|x|$ 非增，故长度 $2J$ 的区间增量以中心在零时最大。纯虚正源 $iv$ 的每个子树都在自身首根前，因为删图只会扩大正无零域，见 [删图稿 (3)](../20261211-conformal-locality/choice/magnetic/delete.md)。通过连续增加 $v$，逐层有 $L_j(iv)\in i[0,\pi/2)$，否则某个子树的根站权在抵达 $\pi/2$ 时消失。于是对 $|\Im z|\le v$ 有 $|\Im L_j(z)|\le\Im L_j(iv)$，所有消元因子和根站余弦均非零。各连通分量相乘也适用。

任意图上的**三站边缘律**都可由树实现。先设三站 $1,2,3$ 互通，写 $q_{ij}=E\sigma_i\sigma_j>0$。令
$$
            t_i=\sqrt{q_{ij}q_{ik}/q_{jk}},\qquad \{i,j,k\}=\{1,2,3\}.
$$
由 GKS，$q_{jk}\ge q_{ij}q_{ik}$，故 $0<t_i\le1$。让独立公平中心自旋以相关系数 $t_i$ 分别传给三个叶，得到零场星形树。$t_i=1$ 时直接与中心合并。两点为 $t_i t_j=q_{ij}$，翻号对称性使三枚二值自旋的全部矩已确定，故联合律相同。不互通时按连通分量处理。因此在任意图的任意三站**同时承载实部和虚部**时有加强版 (4)–(5)，三个站上的 $F$ 凸且相同主块的 $\partial_i C$ 半正定。这个推论尚不涵盖三站之外的任意实场。

## 更换为删站后的相位

对非负实向量 $b$ 写 $A_b(v)=\arg Z(b+i v)$，沿 $sv$ 从零提升。$v\in\mathcal D$ 时有定义，对 $Z(zb+iv)$ 在 $\Re z>0$ 用 Lee–Yang 及 Hurwitz，先把 $b$ 每站加 $\epsilon>0$ 再取极限。$z=0$ 的值非零，排除恒零情形。加一枚新站 $o$，以键 $b_j$ 接各站，则
$$
       M_{\rm new}(\omega,v)
                =\frac{|Z(b+i v)|}{Z(b)}\cos(\omega+A_b(v)).
$$
$A_b(sv)$ 非减，因各站在非负实部时磁化的实部非负，见 [正实部稿](../20261211-conformal-locality/choice/magnetic/odd.md)。故 $0\le\omega,\ \omega+A_b(v)<\pi/2$ 恰是该截面的首根前范围。上节的 $\theta_o=\omega+A_b(v)$。因此要对**所有图**证明首根凸性，等价于
$$
         -\operatorname{Im}\nabla^2\log Z(b+i v)\succeq0
           \qquad (b\ge0,\ v\in\mathcal D,\ A_b(v)<\pi/2).         \tag{6}
$$
充分性用删去任意站 $i$ 后的图和其原来接向各站的键 $b$，必要性用加站图。这里 $\nabla$ 对复场变量求导。条件 (6) 仍待证。
