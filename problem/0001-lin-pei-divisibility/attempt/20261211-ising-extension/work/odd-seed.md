# 含 Ising 向量的奇数例

**命题。** 存在强有理全纯复 VOA $W$，中心荷 $96$，含四个彼此交换的 Ising 向量，且 $\dim W_4$ 为奇数。下文给出一个具体构造。全支撑计数与不动向量的提升已分别由其他研究智能体复核。

这个例子否定“只要含一个 Ising 向量，临界维数就为偶数”。[原题](../../../problem.md)在 $n=4$ 只要求 $3\mid\dim W_4$，这已由 [Ising 部分能量迹](ising.md)保证。

**构造来源。** 四元数作用及后三个码块取自 [Pei 的工作第 5 节](https://arxiv.org/html/2610.33165v1#S5)及其[伴随说明 F.2](https://du-pei-physics.github.io/holomorphic-svoa/details.html#F2)、[长度 96 的证书](https://du-pei-physics.github.io/holomorphic-svoa/certificates/k08_claude_q8.json)。这里重做第一个码块，改用周期拼接。码、全支撑计数和偶邻格的选择均在下文给出。只用玻色格 VOA，以下证明不需要假定自旋理论的异常消失或用 Witten 指数推导玻色特征标。

## 四元数码

取 Lipschitz 四元数 $R=\mathbb Z+\mathbb Zi+\mathbb Zj+\mathbb Zk$，$H=R/3R$。坐标序为 $(1,i,j,k)$，范数 $N$ 为四坐标平方和，在直和上相加。$Q=\{\pm1,\pm i,\pm j,\pm k\}$ 同时左乘各个坐标块。每个非单位元在 $H$ 上都没有非零不动点，因为它有一个幂等于 $-1$。转置均相对普通坐标点积。

记 $s=i+j+k$，$h=1+i$。以下是实正交变换，也能按模三解释，且与左乘作用交换。
\[
 T(a,b)=\tfrac12(-as+b,a-bs),\qquad
 U(a,b)=\tfrac12((a+b)(1-i),(a-b)(1-i)).
\]
总共四个长度 24 的码块。每块有输入 $v\in H$ 和输出 $u\in H$，按顺序把上一块的输出当下一块的输入，末块输出回到首块。各块实际写出的 24 个三元坐标如下。

**第一块。** 坐标 $(x,y,z)\in(H^2)^3$ 满足
\[
 c=T^{\mathsf t}y,\qquad d=U^{\mathsf t}z,\qquad
 x+c+d=0,\qquad x-c=U(u,vh). \tag{1}
\]
给定 $v,u$ 后，$c\in H^2$ 任取，共有八个自由三元坐标。块范数为
\[
 N(x)+N(c)+N(d)=-N(x-c)=N(v)-N(u)
\]
因为 $N(h)=2=-1$。零输入零输出给出的就是 $(x,Tx,Ux)$。

**后三块。** 下面的四位串表示 $H$ 的元素。采用行向量右乘矩阵的约定。$B$ 表示 $H\to H^3$，各 $S_j$ 为 $H^3\to H^3$。这里是上述证书中 $\texttt{B}$ 和 $\texttt{S\_cells}$ 末三项的四元数写法。
\[
\begin{aligned}
 B&=(1000\quad 2120\quad 2211),\\
 S_2&=\begin{pmatrix}2211&1122&0211\\0121&1112&1121\\1111&0212&1212\end{pmatrix},
 &S_3&=\begin{pmatrix}1202&0220&2022\\1120&1120&1002\\1002&0111&0121\end{pmatrix},\\
 S_4&=\begin{pmatrix}0001&2010&0101\\0202&1101&2210\\0101&2101&2110\end{pmatrix}.
\end{aligned}
\]
展开为三元矩阵，有 $BB^{\mathsf t}=-I_4,\ S_jS_j^{\mathsf t}=-I_{12}$。第 $j$ 块取
\[
 (x,y)=(w+uB,\ (w+vB)S_j),\qquad
 w\in H^3,\quad wB^{\mathsf t}=0. \tag{2}
\]
这里也有八个自由三元坐标，块范数仍为 $N(v)-N(u)$。

得到 $Q$ 稳定的线性码 $C\subset\mathbb F_3^{96}$。各块的实写坐标唯一确定标签和自由坐标。例如 (2) 中 $u=-xB^{\mathsf t}$，再由 $yS_j^{-1}$ 恢复 $v$。故 $\dim C=4\cdot4+4\cdot8=48$。块范数相加为零，极化给出 $C=C^\perp$。

## 精确计数

对全支撑词 $\epsilon\in C$，把每位读作 $\pm1$，按其乘积分为两类，数目记 $A_+,A_-$。有
\[
 A_++A_-=2\,933\,720,\qquad A_+-A_-=-41\,640,
 \qquad A_+/8=180\,755,\quad A_-/8=185\,960. \tag{3}
\]
只要使用无符号计数就能判定某个邻格产生奇数。第二项用来明确选出该邻格。

计算方法是在每块对标签 $(v,u)$ 构造 $81\times81$ 矩阵，分别计全支撑词个数和各词坐标乘积之和。四块顺次相乘，取迹即得 (3) 左边两项。第一块只列举满支撑的 $y,z$，由 (1) 反解 $x$ 和两个标签。其余块列举满支撑的 $x$ 和输入 $v$ 即可。下附完整的整数检验，四个无符号矩阵的总和依次为 $2304,2432,3008,2688$。

## 偶邻格的选择

取奇幺模格
\[
 M=\{z/\sqrt3:z\in\mathbb Z^{96},\ z\bmod3\in C\}.
\]
其整性及幺模性由 $C=C^\perp$ 直接得到。记 $M_0$ 为偶范数子格，取 $p=\sqrt3(1,\ldots,1)/2$，$a=\sqrt3 e_1$，定义
\[
 K_+=M_0\cup(p+M_0),\qquad K_-=M_0\cup(p+a+M_0).
\]
$z/\sqrt3$ 的范数奇偶性为 $\sum_i z_i\bmod2$，所以 $2p$ 是特征向量。$2p\in M_0$，$p$ 与 $p+a$ 都有偶范数，均与 $M_0$ 整配对。因此 $K_\pm$ 为正定偶幺模格。每个 $Q$ 元素作用时变号的位置数为偶数，故保持两个邻格。

记 $N_8(L)$ 为格 $L$ 中平方长八的向量数。在 $p+M$ 的各个坐标上，绝对值至少是 $1/(2\sqrt3)$，故最小平方长至少是八，等号只在向量 $\epsilon/(2\sqrt3)$ 上成立。此时 $z=(\epsilon-3\mathbf1)/2$，故 $z\bmod3=-\epsilon\bmod3$，$\sum_i z_i$ 的奇偶性等于变负号的位置数的奇偶性。于是
\[
 N_8(K_\pm)=N_8(M)+A_\pm.
\]

**同余。** 这里有 $N_8(M)\equiv A_++A_-\pmod {16}$。证明如下。令 $F(X,Y)$ 为 $C$ 的普通齐次重量枚举式，$X$ 标记零位。设
\[
 f=X^4+8XY^3,\qquad g=Y^3(X^3-Y^3)^3.
\]
由自对偶性和三元码的有限 Fourier 求和，$F$ 在 $(X,Y)\mapsto ((X+2Y)/\sqrt3,(X-Y)/\sqrt3)$ 下不变。所有重量为三的倍数，故 $Y$ 乘三次单位根也不改变 $F$。直接代入可知 $f,g$ 同样不变。逐次减去 $f$ 的幂的适当倍数消去 $Y^0$ 项，余式被 $Y^3$ 整除，因这两个变换也被各 $(X-\zeta Y)^3$ 整除，其中 $\zeta^3=1$。于是可除以 $g$ 递归，得到
\[
 F=f^{24}+\sum_{j=1}^8 c_j f^{24-3j}g^j.
\]
各非零词的 $Q$ 轨道长八。除去首项 $f^{24}$ 后的系数是八的倍数，逐次比较最低 $Y$ 次数得 $c_j\in8\mathbb Z$。取 $(X,Y)=(0,1)$ 得 $c_8=A_++A_-$。

将 $X,Y$ 分别换成模三余零、余一的整数 $b$ 上的 $\sum t^{b^2}$。此时 $N_8(M)=[t^{24}]F(X,Y)$。因 $X\equiv1\bmod2$，有 $f^{24}\equiv1\bmod16$。在 $\mathbb F_2[t]/(t^{25})$ 中，$Y=t+t^4+t^{16}$，故 $g=(Y+Y^4)^3=t^3$。于是 $N_8(M)\equiv c_8\bmod16$，从而
\[
 N_8(K_+)/8\equiv A_-/8\equiv0,\qquad
 \boxed{N_8(K_-)/8\equiv A_+/8\equiv1\pmod2}. \tag{4}
\]
下文取 $K=K_-$。

## 临界分次

对任意将上述 $Q$ 格作用同态提升到 $V_K$ 的作用，计算不动空间。非单位元没有非零不动格向量，故其迹只来自振子。按 $1,-1$ 和六个四阶元，振子因子分别为
\[
 \prod_{m\ge1}(1-q^m)^{-96},\quad
 \prod_{m\ge1}(1+q^m)^{-96},\quad
 \prod_{m\ge1}(1+q^{2m})^{-48}.
\]
在 $(\mathbb Z/16)[q]/(q^5)$ 中三者均为 $1+8q^4$，由二项展开即得。单位元还要乘格的 theta 级数。于是
\[
 \dim (V_K^Q)_4\equiv N_8(K)/8\equiv1\pmod 2. \tag{5}
\]
若 $Z_{V_K}=P_K(j)$，则还有 $P_K(0)\equiv N_8(K)\bmod16$。由[电流公式中的常数项同余](index.md)，$P_K(0)\equiv\mathrm{CT}(E_2Z_{V_K})\bmod720$。秩 96 的前三个正分次维数均为偶数，故模十六只有 $-24\sigma_1(4)\equiv8$ 需要加到 $\dim(V_K)_4\equiv N_8(K)+8$ 上。

非单位元的扭模最低权依次为 $96/16=6$ 和 $96\cdot3/64=9/2$，由[格扭模公式](https://arxiv.org/pdf/1803.03702#page=8)得到。事实上 $1-g$ 在有理向量空间上可逆，故每个这样的提升分别与标准提升环面共轭，不出现动量平移项。因此需要给出 $V_K^Q$ 的一个全纯扩张，使所加简单模全部来自非单位扭模，这样 (5) 就会保留。

## 不动的 Ising 向量

在第一个块的实坐标中取
\[
 A=\{(a,b)\in R^2:a-bs\in 2R\},\qquad
 E=\{(x,Tx,Ux,0,\ldots,0)/\sqrt3:x\in A\}.
\]
因 $s^2=-3$ 且 $(1+s)(1-i)\equiv0\bmod 2R$，$Tx,Ux$ 都是整坐标。由 (1) 的零标签式，$E\subset M$。三个正交嵌入的归一化给出 $E\cong A$。写 $a=2c+bs$ 就有 $N(a)+N(b)\equiv0\bmod4$，故 $E\subset M_0\subset K$。$A$ 在 $\mathbb Z^8$ 中的指数为十六，所以 $A/\sqrt2$ 是八维正定偶幺模格，$E\cong\sqrt2 E_8$。

现在取任意同态提升 $Q\to\operatorname{Aut}(V_K)$，要求在 Heisenberg 空间上诱导指定格作用。$V_E$ 稳定。$E$ 的所有配对为偶，故其格基可选取平凡二余圈。给定提升在 $V_E$ 上与直接置换 $e^\alpha\mapsto e^{g\alpha}$ 的提升之差是 $\operatorname{Hom}(E,\mathbb C^\times)$ 值一余圈。但作为 $\mathbb Z Q$ 模，
\[
 E\cong R^2\cong
 \left(\operatorname{Ind}_{\{\pm1\}}^Q\mathbb Z_{\rm sgn}\right)^{\oplus2}.
\]
第一同构用坐标 $(c,b)$。由 Shapiro 引理和
$H^1(C_2,\mathbb C^\times_{\rm inv})=\mathbb C^\times/(\mathbb C^\times)^2=0$
（非单位元取逆），该一余圈为余边界。因此在 $V_E$ 上共轭一次即可使用直接置换的提升。这个共轭只用来选向量。

在平凡二余圈基中，置
\[
 X=\sum_{\alpha\in E,\ (\alpha,\alpha)=4} e^\alpha,\qquad
 e=\tfrac1{16}\omega_E+\tfrac1{32}X.
\]
这是标准的 [Ising 向量](https://arxiv.org/pdf/1202.6107#page=7)，此处每根只计一次。直接核对如下。$E$ 有 240 个平方长四的向量，二次矩为 $120I$。每根与 56 根的内积为二，这由将二次矩与该根配对并去掉正负自身得到。格顶点算子给出
\[
 X_3X=240\mathbf1,\qquad X_1X=120\omega_E+56X.
\]
前一系数及后一式的振子项来自相反根。给定和为某一根的有序根对数为 56，给出后一式的动量项。故 $e_3e=\mathbf1/4$，$e_1e=2e$，斜对称给出 $e_2e=0$ 和 $e_0e=\partial e$。在正定格的标准幺正型下 $e$ 为实准初级态，所生成的 Virasoro 真空模简单，因为任何正权奇异向量都与全部后裔正交。将 $e$ 共轭回去即得 $V_K^Q$ 中的 Ising 向量。

**四个彼此交换的 Ising 向量。** 在直接置换的提升下，还可将 $X$ 中各项乘以任意 $\chi\in\operatorname{Hom}(E,\{\pm1\})^Q$ 的值。这个特征群有秩二，由 $R^2$ 的写法可见。这样得到四个不动的 Ising 向量，它们两两正交。为核对这一点，在 $E/2E$ 上取
\[
 q(x)=(x,x)/4\bmod2,\qquad b(x,y)=(x,y)/2\bmod2.
\]
$b$ 非退化。$Y=\ker(1+i)=\operatorname{im}(1+i)$ 有维数四，因为 $i$ 在每个四维块模二作两对交换。$q((1+i)x)=(x,x)/2\bmod2=0$，故 $Y$ 全奇异。对 $Y$ 陪集求和给出 $\sum_x(-1)^{q(x)}=16$，从而恰有 120 个非奇异类。平方长四的向量两两模 $2E$ 不同，除非相差一个符号，因为相差向量若非零其平方长至少为十六。故这 120 类恰由正负根对表示。

任一非平凡不动特征形为 $(-1)^{b(x,\lambda)}$，其中 $0\ne\lambda\in Y$。在 Gauss 和中平移 $\lambda$，得到该特征在全部 240 根上的和为 $-16$。于是任意两个不同的向量 $e',f'$ 的配对为 $4/256-16/1024=0$。它们在 $V_E^+$ 内，故因权一为零而有
$\langle e'_1 f',f'\rangle=\langle e',f'_1 f'\rangle=0$。在标准幺正型中 $e'_1$ 非负，故 $e'_1 f'=0$，即 $f'$ 落在相应的 Ising 交换子中。再同时共轭回去即得所述四个子代数。

## 全纯扩张

下文用 $D_{96}=\{z\in\mathbb Z^{96}:\sum_i z_i\text{ 为偶数}\}$。令 $J$ 在每个四元数块右乘 $s/\sqrt3$，故是与 $Q$ 交换的实正交变换。$J(\sqrt3D_{96})\subset D_{96}$，因为每行的系数和为奇数。$J(p+a)$ 各坐标均为半奇整数。故
\[
 L=J^{-1}\big(D_{96}\cup(J(p+a)+D_{96})\big)
\]
是一个 $D_{96}$ 的自旋陪集扩张经正交变换所得的偶幺模格。该陪集与 $D_{96}$ 都被 $Q$ 保持。$L$ 和 $K$ 同时包含
\[
 \sqrt3D_{96}\ \cup\ (p+a+\sqrt3D_{96}),
\]
此子格在两边的指数均为 $3^{48}$，由体积可见。因而 $F=L\cap K$ 在两边都为奇指数。

这正是[逐次二阶扩张定理](quaternion-orbifold.md)的假设。该定理给出格作用的同态提升以及强有理全纯扩张 $W\supset V_K^Q$，其中 $W_m=(V_K^Q)_m$ 对 $0\le m\le4$ 成立。由 (5)，$\dim W_4$ 奇。四个 Ising 向量均在这个扩张中，命题得证。

[异常的传递](anomaly-transport.md)另记一个张量范畴证明，尚未经独立复核。

## 计数验证

以下 Python 仅检验固定的 (1)–(3)。先断言矩阵 Gram 关系，输出依次为两种计数的迹。

```python
from itertools import product

def add(*xs):
    return tuple(sum(z) % 3 for z in zip(*xs))

def neg(x):
    return tuple(-a % 3 for a in x)

def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return tuple(t % 3 for t in (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
                                 a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e))

def q(s):
    return tuple(map(int, s))

def blocks(x):
    return [x[i:i+4] for i in range(0, len(x), 4)]

def U(x, t):
    a, b = blocks(x)
    return neg(mul(add(a,b), t) + mul(add(a,neg(b)), t))

def adjT(x):
    a, b = blocks(x)
    s = q('0111')
    return neg(add(mul(a,s), b) + add(a,mul(b,s)))

def mat(rows):
    return [[q(t) for t in row.split()] for row in rows]

def apply(v, S):
    return sum((add(*(mul(x,y) for x,y in zip(blocks(v), col)))
                for col in zip(*S)), ())

def sign(x):
    return (-1) ** x.count(2)

def words(n):
    return product((1,2), repeat=n)

H = list(product(range(3), repeat=4))
B = mat(['1000 2120 2211'])
S = [mat(rows) for rows in (
    ['2211 1122 0211', '0121 1112 1121', '1111 0212 1212'],
    ['1202 0220 2022', '1120 1120 1002', '1002 0111 0121'],
    ['0001 2010 0101', '0202 1101 2210', '0101 2101 2110'])]
for M in [B]+S:
    rows = [apply(tuple(int(i==j) for j in range(4*len(M))), M)
            for i in range(4*len(M))]
    for i,x in enumerate(rows):
        for j,y in enumerate(rows):
            assert (sum(a*b for a,b in zip(x,y)) + (i==j)) % 3 == 0

def tables():
    return [[ [0]*81 for _ in H ] for _ in (0,1)]

E = tables()
lab = {U(u + mul(v,q('1100')), q('1200')): (i,j)
       for i,v in enumerate(H) for j,u in enumerate(H)}
assert len(lab) == 81**2
for y in words(8):
    c = adjT(y)
    for z in words(8):
        x = neg(add(c, U(z,q('1100'))))
        if 0 not in x:
            i,j = lab[add(x,neg(c))]
            E[0][i][j] += 1
            E[1][i][j] += sign(x+y+z)

def cell(S):
    M = tables()
    L = [apply(u,B) for u in H]
    LS = [apply(x,S) for x in L]
    for x in words(12):
        u = neg(tuple(sum(a*b for a,b in zip(x,y)) for y in Lbasis))
        j = H.index(u)
        t = apply(add(x,neg(L[j])),S)
        for i,r in enumerate(LS):
            y = add(t,r)
            if 0 not in y:
                M[0][i][j] += 1
                M[1][i][j] += sign(x+y)
    return M

Lbasis = [apply(q(s),B) for s in ('1000','0100','0010','0001')]
Ms = [E] + [cell(m) for m in S]
assert [sum(map(sum,m[0])) for m in Ms] == [2304,2432,3008,2688]
for k in (0,1):
    P = Ms[0][k]
    for M in Ms[1:]:
        P = [[sum(a*b for a,b in zip(x,y)) for y in zip(*M[k])] for x in P]
    print(sum(P[i][i] for i in range(81)))
```
