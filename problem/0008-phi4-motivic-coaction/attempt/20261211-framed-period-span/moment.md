# 六圈角圈与两个字积分

本节将[径向原函数](radial.md)的闭角圈完全写为有限的迭代积分。采用[字原函数和角点常数](word-boundary.md)中的运算。以下省去 $\mathfrak m$ 上标，$\pi^2$ 一律表示 $-\mathbb L^2/4=6\zeta(2)$，$\zeta(5,3)$ 采用首指标对应较大求和整数的约定。单个实数多重 zeta 的普通等式不作为规范提升原则。

## 角圈的系数

在 $\lambda=zw,\ \mu=(1-z)(1-w)$ 下写 $\delta=z-w$。三种支路的规范周期为
\[
\begin{split}
 F_0&=1/\mu,\quad F_j=G_j/\delta\quad(j=1,2),\\
 G_1&=2(\operatorname{Li}_2(z)-\operatorname{Li}_2(w))-\log\lambda(\operatorname{Li}_1(z)-\operatorname{Li}_1(w)),\\
 G_2&=6(\operatorname{Li}_4(z)-\operatorname{Li}_4(w))
    -3\log\lambda(\operatorname{Li}_3(z)-\operatorname{Li}_3(w))
    +\tfrac12\log^2\lambda(\operatorname{Li}_2(z)-\operatorname{Li}_2(w)).
\end{split}
\tag{1}
\]
第一条非平凡支路是[链图](chain.md)的空词，第二条为词 $0$。式 (1) 可由[zigzag 的字公式](zigzag.md)展开，或直接核对 $-\partial_z\partial_w G_1=\delta/(\lambda\mu)$ 和 $-\partial_z\partial_w G_2=G_1/\lambda$。在配对小圈上 $\log\lambda$ 不变，绕一时 $\operatorname{Li}_j(z)$ 增量为 $-\mathbb L\log^{j-1}z/(j-1)!$，另一变量方向相反，代入后两式均相消。三个穿孔只有对数，故[齐次解判据](variation.md)给出同一结果。

有 $F_j(1/z,1/w)=\lambda F_j(z,w)$。对 $j=0$ 代入即可，对 $j=1,2$，取 $-G_j(1/z,1/w)$，依次满足相同的混合偏导方程、反对称性、配对单值性和穿孔阶。由同一判据等于 $G_j$。因而在[径向式 (3)](radial.md)中 $J_\Gamma(1/t)=t^2J_\Gamma(t)$，取逆产生的 $d\log$ 号和圆的方向号相消。设 $0<t<1$，
\[
 D_\Gamma(t)=P_\Gamma(t)-P_\Gamma(1/t),\qquad
 -D_\Gamma'(t)=-J_\Gamma(1/t)/t^2 .
 \tag{2}
\]
由径向式 (6)，$D_\Gamma$ 两端的常数为原图周期和零。因此只要给右边构造字原函数，其上下端常数之差就是规范图周期。理由是在共同基曲线上差的导数为零，故差为常数周期。若用了 $t$ 的平方根覆盖，在正支路上拉回整条微分式，端点常数用同一局部参数；后面得到的字原函数在上端无非恒定的零次对数项时尺度可任取，在一般情形固定 $1-t$ 的单位切向量。

## 切口

取 $R=1/t>1$。在 $w=R/z$ 的角圈上，$\delta$ 的两个零点在半径 $\sqrt R$ 上。将圆稍向内移，仍使 $1<|z|<\sqrt R$。图一侧允许这一扰动，因为 $\operatorname{Re}\mu>0$。使用字一侧时整条变形后的圈及向内的变形均避开这两个点。在负实轴上从 $z,w<0$ 的支路开始，取 $\log(zw)=\log R$。正向圈收缩到切口 $0<x<1$ 的两岸及端点小圆。$z$ 的 $\operatorname{Li}$ 的切口与 $w$ 的切口在 $(1,R)$ 重合，单个因子有跳跃；式 (1) 的组合在这里无跳跃，因为两实对数之和为 $\log R$，代入单值方程恰好抵消。可等价地使用从负实基点绕 $\{0,1\}$ 的生成回路，按路径复合在该段合并两支。$z=0$ 附近两种一形式均为 $O(z)$ 乘对数多项式及 $dz$，故无端点常数。

下岸 $z=x-i0,\ w=y+i0,\ y=R/x$。令 $q=1/y=tx$，置
\[
 u=\log x,\quad v=\log q,\quad b=u+v,\quad l=u-v,\quad
 K=1-xq,\quad W=\log(1-x)-\log(1-q).
\]
两支 $G_j$ 的值，在下岸取加号、上岸取减号，分别为
\[
 A\pm\tfrac{\mathbb L}{2}b,\qquad
 C\pm\tfrac{\mathbb L}{2}\,\frac{uvb}{2},
\]
其中
\[
\begin{split}
 A={}&2(\operatorname{Li}_2(x)+\operatorname{Li}_2(q)-2\zeta(2))+uv+lW,\\
 C={}&6(\operatorname{Li}_4(x)+\operatorname{Li}_4(q))
      -3l(\operatorname{Li}_3(x)-\operatorname{Li}_3(q))\\
    &+\tfrac12l^2(\operatorname{Li}_2(x)+\operatorname{Li}_2(q))
       +\tfrac14u^2v^2-\zeta(2)(u^2+4uv+v^2)-12\zeta(4).
\end{split}
\tag{3}
\]
可由 $\operatorname{Li}_1=-\log(1-z)$ 起逐次按 $d\log y$ 积分核对，$y=1$ 用正切初值。具体地，记 $a=\log y=-v$。$\operatorname{Li}_{2,3,4}(y+i0)$ 减去各自的半跳项 $\mathbb L a^{j-1}/(2(j-1)!)$ 后为
\[
 2\zeta(2)-a^2/2-\operatorname{Li}_2(q),\quad
 2a\zeta(2)-a^3/6+\operatorname{Li}_3(q),\quad
 2\zeta(4)+a^2\zeta(2)-a^4/24-\operatorname{Li}_4(q).
\]
这在字周期环中证明了所用反演，不是仅取普通复数的实部。

下岸从零走向一。将两个跳跃多项式相减、除以 $\mathbb L$，再乘 (2) 的负号和 Jacobian，得到
\[
 -J_\Gamma(1/t)/t^2=
 \operatorname{Reg}\int_0^1 x f_\Gamma(x,tx)\,dx+e_\Gamma(t),
 \tag{4}
\]
\[
 f_M=\frac{-4bA^3+4\pi^2 b^3A}{K^2},\qquad
 f_L=-\frac{buv(A^2-\pi^2b^2)/2+2bAC}{K(1-x)(1-q)}.
 \tag{5}
\]
这里 $d\log z=dx/x$，$\delta=-K/q,\ \mu=-(1-x)(1-q)/q$，说明 (4) 的因子 $x$。

## 小圆

$M$ 在一处只有对数，$e_M=0$。对于 $L$ 令 $h=z-1$，$\log h$ 在负实轴切开。置
\[
\begin{split}
 B_0(t)&=2(\operatorname{Li}_2(t)-\zeta(2))+\log t\,\log(1-t),\\
 C_0(t)&=6\operatorname{Li}_4(t)-3\log t\,\operatorname{Li}_3(t)
 +\tfrac12\log^2 t\,\operatorname{Li}_2(t)+3\log t\,\zeta(3)
 -\tfrac12\zeta(2)\log^2t-6\zeta(4).
\end{split}
\]
由 (3) 的正切展开，$G_1=B_0(t)+\log R\,\log h+O(h\log h)$，$G_2=C_0(t)+O(h\log^j h)$。角圈中有理因子 $dz/[z\delta\mu]$ 在一处的留数为 $-(R-1)^{-2}$。从 $\log\epsilon-\mathbb L/2$ 到 $\log\epsilon+\mathbb L/2$ 积分二次多项式并取 $\log^0\epsilon$，得到
\[
 e_L(t)=\frac{C_0(t)}{(1-t)^2}
       \left[B_0(t)^2-\tfrac13\pi^2\log^2t\right].
 \tag{6}
\]
在 (4) 中取常数的边坐标是 $1-x$，与小圆半径相同。此处先在固定一般 $t$ 的变分中按[闭圈增量](word-boundary.md)取切口系数，并未把无穷小圆与径向临界点同时作未说明的数值极限。

## 径向原函数的端点

(5) 的两个 $f$ 都对称。$x=0,q=0$ 只含对数，单独趋向一时至多简单极点乘对数。令 $a=1-x,\ c=1-q$。在角点吹起的一般正方向上，$u,v,b,l,K$ 均有至少一次正阶，$K$ 恰一次。$\operatorname{Li}_n(1-a)-\zeta(n)$（$n\ge2$）为正阶乘对数，故 $A,C$ 都是正阶。于是 $f_M$ 至少二阶，$f_L$ 至少零阶。在 $q=tx$ 下角点的一般正方向仍相同，因为 $1-tx=(1-t)+(1-x)-(1-t)(1-x)$。这验证[字边界引理式 (1)](word-boundary.md)对两个原函数同时成立。因此 (2)–(4) 给出
\[
 I_\Gamma^{\mathfrak m}=
 \tfrac12\operatorname{Reg}\int_0^1 dx\ \operatorname{Reg}\int_0^1 f_\Gamma(x,q)\,dq
 +\operatorname{Reg}\int_0^1 e_\Gamma(t)\,dt .
 \tag{7}
\]
这里有意保留逐次正切常数。尤其 $L$ 的原始单边积分不必分别收敛。角点引理恰用来控制改变取常数的次序，(6) 是必需的边界项。

## 有理字计算

[程序](moment.py)和[有理关系证书](moment.json)从 (5)–(7) 直接、分别计算两个周期。复现用 `uv run --no-project python -B moment.py`。它复用了旧稿[平方积分算法](https://github.com/TheorySwampland/phi4-period/blob/57a549629788cb534299abb5bd03a0473756a24b/research/phi4-motivic-coaction/work/six-loop-square-bulk.md)的恒等式，输入改为未减去单边极点的两条密度及独立小圆项。与旧稿用有符号关系推出 $L$ 的步骤独立。

为便于检查，二进字 $H_w$ 现在按首字母微分，核为 $dx/x,dx/(1-x)$，$Z(w)=\operatorname{Reg}H_w(1)$。定义
\[
 U_v(x)=\operatorname{Reg}\int_0^1\frac{-x H_v(q)}{1-xq}\,dq,\qquad
 D(v)=\operatorname{Reg}\int_0^1\frac{H_v(q)}{(1-q)^2}\,dq .
\]
$U_\varnothing=-H_1(x)$。用 $\partial_x(-x/K)=-\partial_q(q/K)$ 积分分部，得
\[
 U_{0v}'=-U_v/x-Z(0v)/(1-x),\quad
 U_{1v}'=U_v(1/x+1/(1-x)).
\]
在第二式上端保留截断，边界及 $dq/(1-q)$ 的对数项相消。零点常数全为零。部分分式给出
\[
 \operatorname{Reg}\int_0^1\frac{H_v(q)}{K(1-x)(1-q)}\,dq
 =\frac{Z(1v)+U_v(x)}{(1-x)^2}.
\]
对 $K^{-2}$，空字给 $1/(1-x)$，$0v$ 给 $Z(0v)/(1-x)+U_v/x$，$1v$ 给 $-U_v/(x(1-x))$。这些都由 $1/(xK)$ 的原函数和端点常数得到。

设 $E(w)$ 为 $H_w(1-\epsilon)$ 的一次无对数系数。沿端点路径复合给
\[
 E(w)=\sum_{w=1^a0 1^b v}(-1)^{a+1}\binom{a+b}{a}Z(v).
\]
于是 $D(\varnothing)=-1,\ D(0v)=E(0v)-Z(0v)-Z(1v),\ D(1v)=E(1v)-D(v)$。若遗漏 $E$，二阶极点的正切值就会出错。余下只需 shuffle、对偶、收敛 stuffle 及一次末端正则化。证书的 `dual` 表示字与反转互换零一后的差，`mix` 表示 shuffle 减 stuffle，涉及单独字 $1$ 的发散项先逐字相消。`basis` 是所列收敛指标的积。程序逐个权重将有理关系的整个线性组合与输入字向量逐项比较，无须假设所选基的独立性。

所得结果为
\[
\begin{aligned}
 M&=-\tfrac{6912}{5}\zeta(5,3)+\tfrac{16704}{5}\zeta(8)-2592\zeta(3)\zeta(5),\\
 L&=\tfrac{432}{5}\zeta(5,3)-\tfrac{1044}{5}\zeta(8)+252\zeta(3)\zeta(5),\\
 M+16L&=1440\zeta(3)\zeta(5).
\end{aligned}
\tag{8}
\]
所有式子均为本次的完整实现证明稿，尚待独立复核。
