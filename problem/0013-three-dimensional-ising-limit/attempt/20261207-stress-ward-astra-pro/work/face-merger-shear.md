# 两近根在同一方格内接通的全部剪切

取[原磁窗与单位面元](plaquette-current-support.md)，四角依次为左下 $A$、右下 $B$、左上 $C$、右上 $D$。令 $J$ 为近根之间至少有一条完全由本面四边构成的开路。除四角已连成一片的全部三边树与四边圈外，$J$ 恰含另一类构形：正好两条面边开启，且它们组成接通所选面对角的折路。其余格边完全自由。令 $S_J=\gamma\sum\omega_{yz}\Delta U(J)$ 为原完整切面上这批构形的四点累积量剪切，$U(J)=-2g_i\mathbb P_i(J)$。写 $e=\sinh^2\beta_c$。在正 Coulomb 留数、非零接触尺度上，
$$
                  S_J\le\frac{e}{1-e}W_1+o(1).                       \tag{1}
$$
正好两边的折路中，两根边的总重数各为正偶数的子类在整张切面给严格负的阶一读数。这不限制拐点其余四根格边的重数。若 Ward 匹配成立，**面内完全没有近根通路**的已并合构形须承担
$$
 r(N_1-W_1-S_J)\ge\tfrac15(\mathcal C_R-rW_1)+o(1),\qquad
 r(N_1-W_1-S_J)\ge\tfrac1{100}\mathcal C_R+o(1).                    \tag{2}
$$
弱分支上，$S_J=O(\delta_R)$ 已由[整盒并合半径界](local-merger-radius.md)给出。下文对 $J$ 作精确有限维计算，正留数部分只用磁单腿的 Coulomb 与局部比值输入。

## 三角折路的权

删去四条面边，记剩余图为 $H$。固定两近根 $b,c$ 和其中一条两边折路，拐点为 $w$，另一个闲置角为 $w'$。写
$$
 X_i(v)=(Z_H/Z_G)\langle\sigma_i\sigma_v\rangle_H,\qquad
 Y_i(v)=(Z_H/Z_G)\langle\sigma_{i^c}\sigma_v\rangle_H ,
$$
$i^c$ 为其余三角。单份面外流在这四角的奇点集只可能为 $b,c,w,bcw$，对应四条腿 $B=X_b$, $C=X_c$, $D=X_w$, $T=Y_{w'}$。以下 $uv$ 表示 $u(z)v(y)$，$[u,v]=uv+vu$，$u^2=u(z)u(y)$。保证仅此两根面边开启的 $g_i\mathbb P_i$ 恰为
$$
 o^2(B^2+C^2+D^2+T^2)+e^2([B,C]+[D,T])+oe[B+C,D+T],\quad
 o=\sinh\beta_c\cosh\beta_c.                                          \tag{3}
$$
事实上树上每色的奇边集由本色两个端点和面外奇点唯一确定。面外两色奇点集相同给两条开启边都奇；它们相差 $bc$ 给两条都偶；其余给一奇一偶。每条边在这两种总奇偶条件下的配分和分别为 $o,e$，后者已扣除两色都为零。于是 (3) 的三项正好划分三种实际重数。外部两条腿已经包含完整原归一化。这一分解对两种磁端配对均成立。

## 两镜字符的二乘二系数

取面中心两道过键镜，按 $0,q,n,d=q+n$ 标记四个字符。记 $K_\alpha$ 为原单角的投影磁腿，以磁端所在象限的符号延拓；$M_\alpha$ 为近端再乘 $(1-P)/2$ 的同一腿，$V_\alpha=K_\alpha-M_\alpha$，其中 $P=\sigma_A\sigma_B\sigma_C\sigma_D$。这些都在**原图**测量，$(V,M)$ 分别选择[纯色与四色轨道](plaquette-current-support.md)。删面权在四色时等于一，在纯色 $0,q,n,d$ 上分别为 $u_0=e^{-4\beta_c},u_q=u_n=1,u_d=e^{4\beta_c}$。因此 $X,Y$ 的字符分量分别是 $u_\alpha V_\alpha+M_\alpha,u_\alpha V_\alpha-M_\alpha$。

在 (3) 的两种 $w$ 上相加、取面对角差，再加[四角已接通的确切权 (3)](plaquette-current-support.md)。设 $D_\alpha=(V_\alpha,M_\alpha)^t$。所得 $\Delta(g_i\mathbb P_i(J))/4$ 是对 $(\alpha,\eta)=(0,d),(q,n)$ 求和的
$D_\alpha(z)^t T_{\alpha\eta}D_\eta(y)+D_\alpha(y)^t T_{\alpha\eta}D_\eta(z)$，其中
$$
 T_{0d}=\begin{pmatrix}0&2e e^{-2\beta_c}\\2e e^{2\beta_c}&-4e^2\end{pmatrix},
 \qquad T_{qn}=\begin{pmatrix}0&2e\\2e&4e^2\end{pmatrix}.             \tag{4}
$$
可这样逐项复核。用行 $A,B,C,D$ 和列 $0,q,n,d$ 的字符矩阵
$$
 \begin{pmatrix}1&-1&-1&1\\1&1&-1&-1\\1&-1&1&-1\\1&1&1&1\end{pmatrix}
$$
先在 $u_\alpha V_\alpha,M_\alpha$ 基展开 (3)。两折路之和的 $0,d$ 块为
$\bigl(\begin{smallmatrix}0&2(e+o)^2\\2(e-o)^2&4e^2\end{smallmatrix}\bigr)$，
$q,n$ 块为 $\bigl(\begin{smallmatrix}0&2e\\2e&-4e^2\end{smallmatrix}\bigr)$，用了 $o^2-e^2=e$；两块都已除以四。四角已接通权只把两块的 $M,M$ 元依次减、加 $8e^2$。乘回 $u_0,u_d$ 给 (4)。

## 两对字符各承担一半普通交叉配对

令 $\langle\cdot\rangle_{\rm cut}=\gamma\sum_{x,y,z}\omega_{yz}(\cdot)$。在原格完整切面上恰有
$$
       4\langle[K_0,K_d]\rangle_{\rm cut}
       =-4\langle[K_q,K_n]\rangle_{\rm cut}=W_1/2.                   \tag{5}
$$
确实，在每根 $q$ 线上用一步平移的平均 $A_q=(1+S_q)/2$ 与差 $D_q=(S_q-1)/2$ 表示四个投影；法向的平均与差同理。$A_q^*D_q=-D_q^*A_q$，故将一个投影另一个法向层的两腿求和即给第一个等号。两项相加是普通 Wick 对角差，给第二个等号。原窗两腿乘积带两格差、远尾绝对可和；逐线分部求和的有限端项趋零。

沿任一子列可再提取，使两个纯磁偶字符近似的系数为 $a,b$：$M_0$ 可用 $aK_0$ 代入，$M_q,M_n$ 可分别用 $bK_q,bK_n$ 代入。这里代入针对原窗卷积后的切面乘积，误差为 $o(\delta_R)$。单磁比值及固定面偶极的依据见[两镜磁腿及原窗恢复 (4)–(5)](plaquette-current-support.md)。立方对称交换 $q,n$，Coulomb 核径向，因此两偶极使用同一聚点系数。式 (4) 中每项的总差阶为二，故这个代价在整面求和后成立。尤其 $b$ 有一致的严格正下界。另有 $0\le a\le1/2$，因为 $2M_0=K_0-\langle (P\sigma)_0\sigma_v\rangle$，后一项是四枚三点局部单项式与远自旋的 GKS 非负矩的平均。

定义 $c_R=\langle[K_0,M_d]\rangle_{\rm cut}/\langle[K_0,K_d]\rangle_{\rm cut}$。不需确定 $M_d$ 的宏观磁四极矩。沿每条 $q$ 线关于携带双奇腿的磁端配对切面锚点，$K_0$ 的两值之差有确定符号，$M_d$ 在代表腔介于 $0$ 和 $K_d$ 之间；加回两端的实际象限，逐对都非负。[整行反射比较](plaquette-current-support.md)及非零接触记录保证 $0\le c_R\le1$。这些替换给
$$
 \frac{S_J}{W_1}
 =4e b(1-b)+4e^2 b^2
  -2e\left[e^{-2\beta_c}(1-a)c_R+e^{2\beta_c}a(1-c_R)-2e a c_R\right]
       +o(1).                                                        \tag{6}
$$
负号来自 $U=-2g_i\mathbb P_i$ 和 (5)。括号是 $c_R$ 的仿射函数，在零点为 $e^{2\beta_c}a\ge0$，在一点至少为 $(e^{-2\beta_c}-2e)/2>0$，最后由 $t=\tanh\beta_c<0.253$。故 $S_J/W_1\le4eb-4e(1-e)b^2+o(1)\le e/(1-e)+o(1)$。对子列的上界一致，证 (1)。

若只留 (3) 的 $e^2$ 项，即正偶、正偶两边，$0,d$ 块为 $e^2\bigl(\begin{smallmatrix}0&2u_0\\2u_d&4\end{smallmatrix}\bigr)$；$q,n$ 块为 $e^2\bigl(\begin{smallmatrix}0&-2\\-2&-4\end{smallmatrix}\bigr)$。于是其 $S/W_1$ 为
$$
   -e^2\{4b+2u_0(1-a)c_R+2u_d a(1-c_R)+4a c_R\}+o(1).
$$
这给真实三角接通子类定了整面严格负号。一般的 $S_J$ 仍含原双奇腿的读数 $c_R$。

## 仅经面外格边接通时还须提供的份额

用 $W_1=2\gamma L_c\mathcal C_R+o(1)$、$2\gamma L_c\le r_1$。为从 (1) 得 (2)，须将 $rr_1$ 与 $e/(1-e)$ 在**同一耦合**比较。用边长三格点的 $3^3$ 自由立方体，中心取三个翻号面内键 $-q,+q,-e_2$ 测 $r$，一个面内键测 $r_1$。[翻号配分比关于各键耦合非增](fixed-shift-spectrum.md)，故删除立方体外部给两比值的上界。取[自足耦合区间](source-exterior-deficit.md) $0.2\le t<0.253$，按步长 $1/1000$ 分成 53 段。每段在左端算两个上界之积 $p$，在右端计算 $v=\sinh^2(\operatorname{artanh}t)$。整立方体的整数和可先沿两外层传到中心层，每根横穿键的 $2\times2$ 核给下面一次蝶形更新。
```python
from fractions import Fraction
from math import prod

bonds = [(3*y+x, 3*y+x+1) for y in range(3) for x in range(2)]
bonds += [(a, a+3) for a in range(6)]
states = [[1-2*((a >> k) & 1) for k in range(9)] for a in range(512)]

def ratios(i):
    def layer(s, flipped):
        return prod(1000+i*s[a]*s[b]*(-1 if (a,b) in flipped else 1)
                    for a,b in bonds)
    u = [layer(s, ()) for s in states]
    for k in range(9):
        for a in range(512):
            if (a >> k) & 1:
                continue
            b = a ^ (1 << k)
            x, y = u[a], u[b]
            u[a] = (1000+i)*x + (1000-i)*y
            u[b] = (1000-i)*x + (1000+i)*y
    def Z(flipped):
        return sum(x*x*layer(s, flipped) for x,s in zip(u, states))
    return Fraction(Z({(3,4)})*Z({(3,4),(4,5),(1,4)}), Z(())**2)

for i in range(200, 253):
    p = ratios(i)
    t = Fraction(i+1, 1000)
    v = t*t/(1-t*t)
    assert 1-p/(1-v) > Fraction(1,100)
    assert 1-p/(1-v) > (1-p)/5
```
将 $p$ 换回较小的 $2r\gamma L_c$ 后，两条不等式仍成立。式 (2) 因此对原窗、原格距下的 Ward 所需读数成立。此约束要求近根的一切并图连接都离开该单一面元；这类构形的实际系数仍未算出。
