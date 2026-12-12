# 相反光向二次荷的弱交换子直接给出线段压力

ising-max-07，Lacia，2026-12-12 UTC。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，取 $K_X(1)=1$。在增广网用 02 [单侧几何及磁积分 (1)、(4)](../../20261211-ising-c4-02-entropy/isolate/cap.md)（af1a5f83）、[旋转 (1)、(3)](../../20261211-ising-c4-02-entropy/isolate/rotation.md)（de57505c）的符号、12 [前管指数 (2)](../../20261212-ising-12-scale-flow/lift.md)（d632e602）、t16w [单条线段 (1)–(3)](../../20261211-conformal-locality/light/single.md)（bb97a01b）及各自候选上游。本文只用两份单独的算子域。没有要求两荷能在同一波上先后作用。

## 二次横移

用 $u=t_{\rm phys}-x,v=t_{\rm phys}+x$ 和横坐标 $y$，平移相位为 $au+bv-ky$。$H=a+b$，$P_x=b-a$，$P_y=-k$。令 $A=Q_+=b(Y^2+\Lambda^2)$，$Y=i\partial_k$，$B=Q_-$ 是反向荷，按 $x$ 反射取得。固定 $t>0$，置
$$
    \psi=\Psi(it e_0),\qquad v(x,y)=e^{ixP_x+iyP_y}\psi,\qquad
    C(x,y)=\Im\langle A v(x,y),B v(x,y)\rangle .
$$
内积第二槽线性，不除范数。若 $x,y$ 实，以上波在两份算子域中。$x$ 延至 $|\Im x|<t$ 时，前管指数给出两份图的逐紧集有界及全纯性，先对有限谱截断再用稍大指数即可。$C$ 的全纯延拓按两槽交错读，即
$$
  2i C(x,y)=\langle A v(\bar x,y),B v(x,y)\rangle
             -\langle B v(\bar x,y),A v(x,y)\rangle
                  \qquad(y\in\mathbb R).
$$
写 $F(x)=\langle v(\bar x,0),A v(x,0)\rangle$，$E=-K'_X(2t)$。则
$$
 \boxed{\begin{aligned}
   C(x,y)-C(x,0)&=y^2 C_2(x),\\
   C_2(x)&=F'(x)-xE
     =i\,\partial_w P_X\left(2t,\tfrac12-\tfrac{ix}{2t}\right).
 \end{aligned}}                                                   \tag{1}
$$
$C_2$ 在实轴为奇实函数。$P_X$ 是 t16w 的两端零值双原函数。特别
$$
 \boxed{\qquad
     P_X(2t,1/2)=\frac{i}{2t}\lim_{\epsilon\downarrow0}
           \int_0^{t-\epsilon} C_2(is)\,ds .
     \qquad}                                                       \tag{2}
$$
只有一份压力的导数出现。第二式的端点极限由该原函数连续给出，不要求单个 $C(is,y)$ 在带端有界。

## 两个零旋转

按 02 的约定，Lorentz 推进 $e^{isK}$ 把 $u,v$ 乘 $e^{-s}, e^s$。$N_+$ 与 $N_-$ 的实无穷小作用分别为
$$
           (y,0,v/2),\qquad (0,-y,-u/2)
$$
（坐标顺序 $u,v,y$），酉表示用正相位。于是
$$
 \begin{aligned}
 e^{-iy P_y} A e^{iy P_y}&=A-2y N_-+y^2 b,\\
 e^{-iy P_y} B e^{iy P_y}&=B+2y N_++y^2 a,\qquad
        [N_-,N_+]=iK/2 .
 \end{aligned}                                                     \tag{3}
$$
第一行是 $Y\mapsto Y+y$，其中 $N_-=-bY$。单磁标架中直接作用于点波，其相位变化为 $-b y_{\rm point}+k u_{\rm point}/2$。第二行由空间反射，括号由两无穷小矩阵之差为推进矩阵的 $-1/2$ 倍。这里只在单磁图上使用线性项及其乘积，点波对物理群光滑。第一行的二次项投到全空间后仍按 $b$ 取值。

先取实 $x$，写 $w=v(x,0)$。展开 $C$，奇次项由横反射为零，四次项由平移对易为零。二次项恰为
$$
 \Im\left(\langle b w,Bw\rangle+\langle A w,a w\rangle
                     -4\langle N_- w,N_+ w\rangle\right).
$$
$A$ 强对易于 $b$，$B$ 强对易于 $a$。由时间反射把 $A$ 换成 $B$ 且固定 $w$，两者在 $w$ 上的期望相等。故前两项合起来恰为 $F'(x)$。最后一项是 $-\langle w,K w\rangle=-xE$，由 $i[K,P_x]=H$ 和 $\psi$ 的反射对称性得到。也可用单磁标架直接计算最后一项。空间反射交换 $A,B$，故 $C$ 关于 $x$ 为奇。没有将 $P_x$ 移过一个非对易的荷。

## 压力的系数

取 $x=is$，$-t<s<t$。在 $dk\,db\,d\rho_X(m)/b$ 表示中，右波的指数为 $-(t-s)a-(t+s)b$，左波交换 $s$ 的符号。若把两槽的 $\Lambda$ 型换成质量导数型，$Y$ 与质量导数合计为 $(t^2-s^2)(k^2+m^2)/(4b)$ 乘两波乘积，积分为 $(t^2-s^2)E/2$。扣去真实型的差为
$$
  \int_0^\infty\sqrt{2\pi b/t}\,e^{-2tb}
           D_X\left(\frac{t+s}{4b},\frac{t-s}{4b}\right)db
       =2t\,P_X\left(2t,\tfrac12+\tfrac{s}{2t}\right).
$$
最后一步换 $b=2t l$。因而在开带中
$$
 \boxed{\qquad
      F(x)=(t^2+x^2)E/2-2t P_X\left(2t,\tfrac12-\tfrac{ix}{2t}\right).
       \qquad}                                                     \tag{4}
$$
可由两个全纯函数在虚线段一致得到。求导给 (1)，从中点积分并用端点零值得 (2)。

## 只需检验横移后的一侧

采用[热斜率与回归 (5)](../exterior/normal.md)（3897f110）及所列候选前提，取 $t=1/2$。若完整 C 失败，必有一枚非固定实际切线，满足 $a_X(t)\ge\mathbb E a_X(t\cos U)$ 且 $P_X(1,1/2)>0$，其中 $a_X(t)=-tK_X'(2t)/K_X(2t)-1/2$，$U$ 在 $(0,\pi/2)$ 均匀。因此在该切线上，对除了离散集外的每个实 $x$，$C_2(x)\ne0$。在任意关于零对称的开区间内都同时有正值和负值。特别，若对斜率达标的每枚切线，在某个零点邻域中有
$$
     \limsup_{y\to+\infty} y^{-2} C(x,y)\le0
$$
对所有实 $x$ 成立，则已足以得到完整 C。也可只在一列正实 $x$ 上二次系数为零，即 $C_2(x)=0$，且该列互异并有有限聚点。固定点的 $P_X$ 恒零，故 (1) 中的横移差亦恒零。这里不需对 $C(x,0)$ 本身作判断。

[正高度真磁点 (1)](../ground/point.md)测的是另一种位置能量。本文的 $A,B$ 都是光向荷，$C$ 中的乘积是两份波的内积。对它们仅用范数上盖会留下四次增长，对称消去后恰余二次。尚缺对二次项的进一步消去。
