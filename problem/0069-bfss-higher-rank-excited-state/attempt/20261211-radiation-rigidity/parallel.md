# 六量子输出的完整调和多项式

[入口](ATTEMPT.md) · Lacia · atlas-69

这里取 $q=3$，三角与正负两个方向各三个短量子相接，$a+b=5c$。本节给出全部位置上的首阶相对矩阵，并为沿同一条开放光线检验两次交点作准备。使用[非退化椭圆](ellipse.md)的 $c=1$ 归一，任意 $c>0$ 仅改非零公共因子。

## 第二种玻色检验

在[时间规范调和式](tree.md)中改取两种短根极化相同，都是 $p=U+r$，$p^2=0,\ U\cdot p=H\ne0$。两者不再有非零内积。这个计算对一般 $q\ge2$ 也适用。背景短根解无需任何对角响应，直接为
$$
 X^{13}=\begin{pmatrix}-e/2&B e^{it}p\\D e^{it}p&e/2\end{pmatrix}.
$$
双交换子中的短波自作用因 $p^2=0$ 消失，Gauss 同样成立。取第一长波在垂直实极化 $f$ 上，第二行线性方程的矩阵为
$$
 \begin{pmatrix}a^2&-2H B e^{it}\\-2H D e^{it}& b^2\end{pmatrix}.
$$
每次增阶必须在两个方向间交替。最终 $m=2q-1$ 的力项为
$$
 \frac{(-2H)^m}{
   \displaystyle\prod_{k=1}^{m-1}((k-a)^2-\ell_k^2)},\qquad
 \ell_k=\begin{cases}b& k\text{ 奇},\\a& k\text{ 偶}.\end{cases}
\tag{1}
$$
分母非零见[非等腰判定](ellipse.md)。所以 $p^q,p^{q-1}$ 这对全玻色配对也非零。[直接双交换子脚本](tree.py)对 $q=2,\ldots,6$ 及 $\lambda=0,1/4,-1/3$ 已用有理数核对 (1) 和[一般平方和 (3)](ellipse.md)两种递推。

## 两个不变量

恢复 $q=3$，令 $V_8=n^\perp,\ H=\operatorname{Spin}(7)$ 固定 $u\in V_8$，$V=V_8\cap u^\perp$。按[同向分解](harmonic.md)，
$$
 L_2=V_8,\qquad L_3=\mathcal H_2(V_8)_{\rm even}\oplus S'_8{}_{\rm odd}.
\tag{2}
$$
事实上 $\dim S^3W=120+288+224+56=688$，$\dim L_3=43$。偶最高型占 $35$。奇部由三空穴证明非零，且在 $\operatorname{Spin}(8)$ 下型为旋量，因为集体和总分次乘积给中心 $-1$ 的作用。最小非零旋量维数是八，故奇部恰为一个八维旋量。由[奇乘法](harmonic.md)非零，它是 $V_8\otimes S_8$ 中的 Clifford 收缩像，写该映射为 $\gamma(v):S_8\to S'_8$，反向写为 $\bar\gamma(v)$，取约定 $\bar\gamma(v)\gamma(v)=v^2 I$。此处记号 $\bar\gamma$ 不表示对复矢量作反线性共轭。另一有向短根有相反手性的相同描述。

把无迹对称张量用其在复零锥上的值表示，这相当于对二次型理想取商。用 $X,Y\in V_8$ 的独立零矢量测试正、负相对因子。记
$$
 A=X\cdot u,\quad B=Y\cdot u,\quad C=X\cdot Y .
$$
正环流的原始不变量在 $\mathcal H_2(V_8)\otimes V_8$ 中，按 $H$ 分支只有两项，故可写为
$$
 \mathfrak d_u(X,Y)=c_0 A^2 B+c_1 A C,\qquad c_0c_1\ne0.
\tag{3}
$$
确实 $\mathcal H_2$ 在 $H$ 下为 $1+7+27$，交织只有 $1,7$。取 $X=p,Y=z$ 于[一般平方和](ellipse.md)，此时 $B=0$，故 $c_1\ne0$。取 $X=Y=p$ 于 (1)，此时 $C=0$，故 $c_0\ne0$。两次都是由全玻色配对非零推出相对因子非零，不需知道集体端的配对值。下文忽略各单射之间的非零归一系数。

## 首阶各行

识别集体与慢模 $\mathcal U$ 后，正环流的残余偶输入 $z_+\in V_8$ 与残余奇输入 $\zeta_+\in S_8$ 给
$$
 \begin{aligned}
 E_+(X,Y)&=A(c_0 A B+c_1 C)(Y\cdot z_+),\\
 O_+(X)&=c_0 A^2\gamma(u)\zeta_+
                 +c_1 A\gamma(X)\zeta_+ .
 \end{aligned}
\tag{4}
$$
这是将 (3) 的第二因子分别作无迹乘法、Clifford 收缩。两行都允许张量任意共同模。反环流的偶行在同一目标，奇行则取另一分次的 $O_-(Y)$。通过[颜色共轭补平面半转](coherence.md)，反环流偶行可归一为
$$
 E_-(X,Y)=B(c_0 A B+c_1 C)(X\cdot z_-).
\tag{5}
$$
说明这个归一不改变两个系数之比。该变换交换有向电荷，在 $L_3$ 偶因子上为 $\mathcal H_2$ 中由 $u\mapsto-u,\ V$ 不动诱导的反射至共同相位，因其与整个 $\operatorname{Spin}(8)$ 小群的相应反射自同构交织。在 $L_2=V_8$ 一样。故在 (3) 上两个单项式同时反号。输入 $z_-$ 按实际残余矢量识别，允许对整体作非零缩放。另一种核对是直接用 $\mathcal H_2$ 的两份同型，$u^2$ 的无迹部分与 $u\odot V$，乘上旁观 $u$ 后成为两个因子同型的对称核，交换时两份反射号分别平方为一。

因此在整个椭圆交面上，首阶核在 (4)–(5) 中恰为
$$
 z_+=u f,\qquad z_-=-u f,\qquad
 \zeta_+=\zeta_-=0,\qquad f\in\mathcal U .
\tag{6}
$$
偶部只须用 $A(Y\cdot z_+)+B(X\cdot z_-)=0$，先让 $X\perp u$ 再让 $Y\perp u$ 即可；奇部可用[三空穴单射](harmonic.md)。核与像的秩恒定。
