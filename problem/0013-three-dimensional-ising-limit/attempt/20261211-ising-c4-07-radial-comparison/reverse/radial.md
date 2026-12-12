# 只用一个径向收缩的类时检验

Lacia，ising-c4-07。采用[无穷平均 (1)–(4)](aggregate.md)、[两内点 (1)–(6)](pair.md)、[三迹 (1)、(6)](log.md)及各自上游候选。取伸缩不变的正 $\sigma$ 有限测度 $\pi$，$0<\int B\,d\pi<\infty$。这里 $T$ 取原应力，$\theta$ 是 Lorentz 迹。单迹外波空间 $\mathcal L$ 不乘任意中心权。

## 命题

取
$$
               J(x,y)=(x-y)^\mu(x-y)^\nu T_{\mu\nu}(x).
$$
则对**每枚**非零 $\psi\in\mathcal L$，必有
$$
     \boxed{\qquad
          \langle\psi,\{J(x,y),\theta(y)\}\Omega\rangle
                     \not\equiv0\qquad(y\prec x).
              \qquad}                                              \tag{1}
$$
$\Omega$ 表逐纤维取真空后的可积截面，非零按严格类时开集内紧支光滑测试读。与[混合判据](aggregate.md#结论)相比这里只要一个实标量，且不要求先检验三迹。以下给反证。若某枚非零 $\psi$ 上恒为零，由共同平移、Lorentz 及实伸缩的协变和单迹单重性，在全部 $\mathcal L$ 上恒为零。$J$ 的多项式因子在两点同时反号时不变，在 Fourier 侧只求导。因此[两点等价](pair.md)的证明给径向收缩后另一枚外迹的早晚端点交换。

## 欧氏记号与两个一阶恒等式

令 $x$ 为应力位置，$y,z$ 为两迹位置。以下取欧氏分离三点平均，$\Theta$ 是欧氏迹。置
$$
 \begin{gathered}
  a=x-y,\qquad b=x-z,\qquad u=a^2,\quad v=b^2,\quad w=(y-z)^2,\\
  G_{ij}=\int\langle T^E_{ij}(x)\Theta(y)\Theta(z)\rangle_X\,d\pi(X),
         \qquad F=\operatorname{tr}G,\\
       R=G(a,a),\qquad S=G(a,b),\qquad R'=G(b,b)=R(v,u,w).
 \end{gathered}
$$
$F$ 对三个变量全对称。以 $u,v,w$ 同比计，$F$ 次数为 $-9/2$，$R$ 次数为 $-7/2$。

只在 $z$ 作外点使用[三应力稿 (5)](../orbit/triple.md#两个距离的共同次数)中 $m=2$ 的第二个方程。此时 $a$ 是内点对的固定矢量，收缩和外点微分相容，证明只需 $R$ 的端点交换。更明确地，固定 $u$，在等腰 $v=w$ 处对 $(v-w)/2$ 作 $l$ 次 Taylor 取系数。端点交换和严格类空交换给时间差分布两点支撑，故该系数为 $((v+w)/2)^{-j}$ 的有限和，$j\le l+9$。远端旋转中 $a$ 随内点一同旋转，不付外点长度，给 $j\ge l+2$。能带上盖及高角动量在无穷平均下见[实时间与角估计](aggregate.md#延拓和角动量)。因而
$$
   \prod_{k=2}^9 (v\partial_v+w\partial_w+k)R=0,\qquad
       R=\sum_{k=2}^9 u^{k-7/2} R_k(v,w).                            \tag{2}
$$
各 $R_k$ 为次数 $-k$ 的实解析函数，先在等边三角形的小盒上取，均由插值唯一。这里没有对另一组距离套用端点交换。

固定 $w$，以 $y,z$ 连线为轴，非共线时用 $(u,v,\phi)$ 作为 $x$ 的坐标，$\phi$ 为方位角。体积元是 $du\,dv\,d\phi/(4\sqrt w)$，因为沿轴坐标 $t$ 和垂轴半径 $r$ 给 $u=t^2+r^2,\ v=(t-\sqrt w)^2+r^2$。由分离守恒，$\operatorname{div}(G a)=F=\operatorname{div}(G b)$。方位角分量与 $\phi$ 无关，其余分量由 $\nabla u=2a,\nabla v=2b$ 得出，故
$$
 \boxed{\quad
   F=2(R_u+S_v)=2(S_u+R'_v),\qquad
     (\partial_u-\partial_v)F=2(\partial_u^2R-\partial_v^2R').
   \quad}                                                          \tag{3}
$$
此处体积元不依赖 $u,v$ 用到三维。以下证明 (2)–(3) 迫使 $F$ 为有限半奇幂 Laurent 和。只知 (2) 时，直接把 $R_k$ 当作 Laurent 和是不够的。

## 两变量系数

写三变量 $x_1,x_2,x_3=u,v,w$，这三枚 $x_i$ 自此仅表距离平方。设
$$
 \begin{gathered}
   H(u;v,w)=2\partial_u^2 R(u,v,w)
               =\sum_{k=2}^9 u^{a_k} A_k(v,w),\qquad a_k=k-11/2,\\
   A_k=2(k-7/2)(k-9/2)R_k,\qquad
   h_{12}=(\partial_u-\partial_v)F=H(u;v,w)-H(v;u,w).
 \end{gathered}
$$
以循环置换定 $h_{23},h_{31}$。称两变量的有限和 $\sum v^b w^c(p_{bc}+q_{bc}\log(v/w))$ 为下式中的允许形式，其中 $b,c\in\mathbb Z+1/2$，所有系数实。则
$$
     A_k(v,w)-A_k(w,v),\qquad
              (\partial_v-\partial_w)A_k(v,w)
                        \quad\text{均有允许形式}.                   \tag{4}
$$

确实，$P(t)=\prod_{k=2}^9(t-a_k)$，$E_v=v\partial_v$，其余类推。对
$$
  h_{12}+h_{23}+h_{31}=0,\qquad
        \partial_w h_{12}+\partial_u h_{23}+\partial_v h_{31}=0
$$
分别施以 $P(E_v)P(E_w)$。第一式里首变量为 $v,w$ 的 $H$ 项全消。第二式中这些 $H$ 的首变量未被前置导数触及，也全部消去。按 $u^{a_k}$ 取独立系数，故
$$
  A_k(v,w)-A_k(w,v),\qquad
           \partial_w A_k(v,w)-\partial_v[A_k(w,v)]
$$
均被 $P(E_v)P(E_w)$ 消灭。若该函数次数为整数 $d$，则是 $P(E_v)P(d-E_v)$ 的核。两个多项式各自根单纯且均为半奇整数，合并重数至多二，故解正为允许形式的一部分。将前一函数的 $v$ 导数从后一函数扣除即得 (4)，差一个整体负号。不能忽略这一步可能有重根。

以 $t=v/w$，$A_k(v,w)=w^{-k}f_k(t)$。由 (4)，$(1+t)f_k'(t)+k f_k(t)$ 是半奇幂乘至多一次 $\log t$ 的有限和。乘 $(1+t)^{k-1}$ 后是 $[(1+t)^k f_k(t)]'$。因为 $k\ge2$，被积式仍只含半奇幂，不遇到 $t^{-1}$。所以
$$
     f_k(t)=\frac{c_k+\sqrt t\,[P_k(t)+Q_k(t)\log t]}{(1+t)^k}
                                                                   \tag{5}
$$
其中 $P_k,Q_k$ 为实 Laurent 多项式，$c_k\in\mathbb R$。且在 $-1$ 的任一局部分支，$(\sqrt t Q_k)'$ 有至少 $k-1$ 阶零点，由导数式取 $\log t$ 的系数即可。先在等边小盒证明 (5)，再由实解析性将 (2)、(5) 的组合延至全部严格三角形，进而连续到互异共线点。


## 共线与管内延拓

先证每个 $Q_k$ 都能被 $(1+t)^k$ 整除。在共线点取 $w=1$，$u=s^2,\ v=(1+s)^2$，$s>0$，则两个径向收缩只差长度平方之比，
$$
                R(u,v,1)/u=R(v,u,1)/v .
$$
左边是 $s$ 的有理函数加有理函数乘 $\log(1+s)$，右边同样但只含 $\log s$。三份 $1,\log s,\log(1+s)$ 在有理函数上独立，沿复路径分别绕零和负一一周即可。因此令 $d_k=[2(k-7/2)(k-9/2)]^{-1}\ne0$，有有理恒等式
$$
        \sum_{k=2}^9 d_k s^{2k-9}
             \frac{Q_k((1+s)^2)}{(1+(1+s)^2)^k}=0 .
$$
在 $s=-1+i$，若最大 $k$ 的 $Q_k(-1)\ne0$，会有唯一的最高阶极点。故 $Q_9(-1)=0$。由 (5) 后的导数零点，$Q_9$ 实际在 $-1$ 有至少九阶零点。该项不再产生极点，依次降到 $k=2$ 即得全体整除。

再证 $c_k=0$ 且 $P_k$ 也有相同整除性。使用 $z$ 居中的 Wightman 管，取连续两段复矢量 $Z_1,Z_2$，虚部均严格未来，记
$$
    v=-Z_1^2,\qquad w=-Z_2^2,\qquad u=-(Z_1+Z_2)^2 .
$$
两段可取从 $x$ 到 $z$、从 $z$ 到 $y$ 的位移。外点顺序在此处可以改变，因为用的是原始局部场的欧氏分离恒等式。三份距离都在割去非正实轴的平面内，取各自主支。特别 $\sqrt{v/w}$ 及 $\log(v/w)$ 按 $\sqrt v/\sqrt w$ 和 $\log v-\log w$ 读取。由欧氏开片上的全纯唯一性，(2)、(5) 乘 $(v+w)^9$ 后的组合在整个管内成立，左边是相应三点的 Wick 收缩。实正欧氏时间差及实空间位移组成全实开片。此处无需预先将左边视为三个不变量的单值函数。

取 $a>0$，$l=\sqrt{1+a^2}$，令
$$
         Z_1=(l+i,a,0),\qquad Z_2=(-l+i,a,0).
$$
此时 $v=-2il,\ w=2il,\ u=4l^2$，故 $t=v/w=-1$，$\sqrt v/\sqrt w=-i$。若 (5) 各项在该分支有最高正极点阶 $j$，取 $\lambda_k$ 为各自的 $(1+t)^{-j}$ 系数。乘 $(1+t)^j$ 再在这些点取值，左边为零，故
$$
                        \sum_k d_k \lambda_k(u/w)^k=0 .
$$
确实可先沿 $v+w\ne0$ 的邻点代入等式，最后取极限。$u/w=-2il$ 遍历一个区间，得全部 $\lambda_k=0$，矛盾。因此每个 $f_k$ 在此分支无极点。已知 $Q_k$ 整除，故 $c_k-iP_k(-1)=0$，实系数给 $c_k=P_k(-1)=0$。再由无极点知 $P_k$ 也有至少 $k$ 阶零点。

所以 $H(u;v,w)$ 的每项为 $u^a v^b w^c$ 乘常数或乘 $\log(v/w)$，三枚指数均为半奇整数，$a+b+c=-11/2$，且
$$
                 a\ge -7/2,\qquad
          \text{系数不含 }\log u .                                \tag{6}
$$
其中 $a=a_k$，$b$ 由 $\sqrt t$ 给出，$c=-k-b$。不能在此处直接把 $Q_k$ 视为零。

## 切向导数的有限原函数

令 $e_i$ 为指数坐标的第 $i$ 个单位向量，$\ell_i=\log x_i$。以 $x^\beta$ 展开 $h_{ij}$，系数 $h_{ij,\beta}$ 为至多一次的 $\ell$ 多项式且在同时平移三个 $\ell_i$ 时不变。只需 $\beta_i\in\mathbb Z+1/2,\ \sum_i\beta_i=-11/2$。这类有限和的系数唯一，可在对数直积盒上逐次用一元指数多项式的线性独立性。定义可逆线性变换
$$
     U_\alpha=\prod_{l=1}^3\Gamma(\alpha_l+1+\partial_{\ell_l})
$$
作用于上述一次多项式，每因子只取常数项和一次 Taylor 项。半奇整数保证没有 Gamma 极点或零点。由 Gamma 递推有
$$
      U_{\alpha-e_i}(\alpha_i+\partial_{\ell_i})=U_\alpha .
$$
因此对单项 $x^\alpha p(\ell)$ 求 $\partial_i$ 后在新指数上取 $U_{\alpha-e_i}$，等同于直接取 $U_\alpha p$。记 $\widehat h_{ij,\beta}=U_\beta h_{ij,\beta}$。

在顶点 $\alpha\in(\mathbb Z+1/2)^3,\ \sum\alpha_i=-9/2$ 的三角格上，给有向边 $\beta+e_j\to\beta+e_i$ 赋值 $\widehat h_{ij,\beta}$。每个基本三角形的有向和为零。一类来自 $h_{12}+h_{23}+h_{31}=0$，另一类来自
$\partial_3 h_{12}+\partial_1 h_{23}+\partial_2 h_{31}=0$ 在总次数 $-13/2$ 层的变换系数。任一有限闭路分解成基本三角形边界之和，沿路积分得到顶点值 $p_\alpha$ 满足
$$
       p_{\beta+e_i}-p_{\beta+e_j}=\widehat h_{ij,\beta}.            \tag{7}
$$
因边值有限支撑，在充分大盒外的连通部分顶点值恒定，减掉该常数后 $p_\alpha$ 有限支撑且唯一。它仍是对数的一次以下多项式，同时平移不变，并按三个变量等变。这些性质由边值和唯一性传递。

置 $F_1=\sum_\alpha x^\alpha U_\alpha^{-1}p_\alpha$。由 (7) 其所有切向导数 $\partial_i-\partial_j$ 与 $F$ 一致。故在等边小盒上 $F-F_1$ 只依赖 $u+v+w$，按齐次性为 $K(u+v+w)^{-9/2}$。常数 $K$ 必为零。事实上
$$
                   (F-F_1)^2 (u+v+w)^9=K^2
$$
可按前节同一 Wightman 管延拓，$F_1$ 用单个距离的幂与对数主支。在前节两段复矢量中改 $l=\sqrt{3(1+a^2)}$，则 $u+v+w=0$，而单个距离平方均非零。故 $F=F_1$。实解析唯一性传到全部严格三角形。

## 对数所在的指数

设 $\alpha_i<-5/2$。取 $j\ne i$，$\beta=\alpha-e_i$，于是 $\beta_i<-7/2$。由 (6)，$h_{ij,\beta}$ 中以 $x_i$ 为首变量的 $H$ 项为零。另一项以 $x_j$ 为首变量，故不含 $\ell_j$。作用 $U_\beta$ 也不产生该变量。(7) 遂给
$$
          [\ell_j]p_\alpha=[\ell_j]p_{\alpha-e_i+e_j}.
$$
迭代时 $\alpha_i$ 只会再减小，有限支撑使该系数为零。对两个 $j\ne i$ 均如此，同时平移不变性再消去 $\ell_i$ 的系数。回用 $U_\alpha^{-1}$ 后结论不变。因此 $F$ 中的对数部分只能是
$$
     (uvw)^{-5/2}\big(L_u\log u+L_v\log v+L_w\log w\big),\qquad
                             L_u+L_v+L_w=0,                        \tag{8}
$$
其中 $L_i$ 为三次齐次多项式，随变量置换。这里没有对常数项的最小指数作同样断言，也未假设 $H(u;v,w)=H(u;w,v)$。

## 球通量去掉所有对数

令 $w=1,\ u=s^2,\ v=1-2s t+s^2$，$t$ 为角余弦。由 (2)，
$$
         \Phi(s)=s^3\int_{S^2}n_i n_j G_{ij}(y+sn,y,z)\,dn
                      =s\int_{S^2} R(s^2,1-2st+s^2,1)\,dn
$$
是 $s=0$ 附近的收敛 Laurent 展开，负幂项有限。这里 $R_k(v,1)$ 在 $v=1$ 附近实解析，故能按角度一致展开。分离守恒给 $\Phi'(s)=s^2\int_{S^2}F\,dn$。在右边除 $\log u$ 之外所有项都是普通 Laurent 展开，特别 $\log v$ 解析。因此令 $q=s^2$，有
$$
                 \int_{-1}^1 v^{-5/2} L_u(q,v,1)\,\frac{dt}{2}=0 .
                                                                    \tag{9}
$$
写
$$
 L_u=a u^3+b u^2(v+w)+c u(v^2+w^2)+d(v^3+w^3)+e vw(v+w)+fuvw .
$$
(8) 给 $a=-2d,\ b+c+e=0,\ f=0$。四个角积分直接为
$$
 \int_{-1}^1 v^{j-5/2}\frac{dt}{2}
       =\left(\frac{1+q/3}{(1-q)^3},\frac1{1-q},1,1+q/3\right)_j,
                              \qquad j=0,1,2,3,\quad 0<s<1 .
$$
故 (9) 是有理恒等式
$$
    (a q^3+b q^2+c q+d)\frac{1+q/3}{(1-q)^3}
       +\frac{b q^2+e}{1-q}+c q+e+d(1+q/3)=0 .
$$
取 $q=0$ 得 $e=-d$，从而 $b+c=d$。第一项分子中三次式在 $q=1$ 的值已为零。由二阶极点消去得 $3a+2b+c=0$，即 $b=5d,\ c=-4d$。一次极点的系数遂为 $4(3a+b)/3+b+e=8d/3$，迫使 $d=0$。所有 $L_i$ 均为零。

## 结束反证

现有 $F$ 为三枚距离平方各取半奇幂的有限 Laurent 和。按各 Wightman 管的主支延拓，在两个严格类时相邻点交换时，只有它们之间的一份幂改变割边，每项都变号。即使第三点可能落在光锥上，也保持该分布等式。确实在类时紧片这条边因子各阶光滑收敛，其余两因子是独立差变量上的管边界张量积。于是三迹满足[两点稿 (1)](pair.md)，外点可用单迹闭空间稠密性扩张。

由[三迹损失公式](aggregate.md#读出损失)，$\Phi(s)$ 必含非零的对数项 $4\pi_{\rm c}b_0\log s$，其中 $b_0=-192 A K_*/\pi_{\rm c}^3<0$。这与前节直接由 (2) 得到的 Laurent 展开矛盾，证明 (1)。在 $K_*=\infty$ 时，三迹反交换本身已与[全轴跃度](../nulljump/form.md)矛盾。整步没有求解全体守恒三应力的线性方程组。

(1) 是对非零平衡测度的必要限制。单独的径向反交换仍没有被证明消失，故未推出 Comparator C。
