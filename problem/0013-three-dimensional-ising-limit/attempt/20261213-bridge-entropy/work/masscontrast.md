# 若反射残差是纯六次幂，迹振荡至少五倍

## 1　附加前提和结论

沿用[热混合稿 (5)、(7)](drift.md)及其紧不变集 $M$。本稿**另假设**在所考察的轨道上，存在常数 $C>0$ 使
$$
              V(r):=b(r)-f(r)^2/K(r)=C r^{-6}.                    \tag{1}
$$
$V$ 是两个分离点的反射内积中扣热后的残差。单有球面预测二次范数的精确六次幂还不能直接代入 (1)。该附加条件在换单位下不变，并传给轨道闭包。候选结论为
$$
      \boxed{\quad
          \frac{\sup_{r>0}r^6 b(r)}{\inf_{r>0}r^6 b(r)}
                      > \frac{25+4\sqrt{34}}9 >5.36 .
      \quad}                                                       \tag{2}
$$
并且在所有满足 (1) 的轨道上，每个足够长的对数区间内已有 (2) 的振荡。这里的常数独立于 $C$ 和热滑动幂常数。还得到关于热斜率的二、三阶矩约束。

## 2　闭合变量

$t=\log r$，撇号表示 $\partial_t$，在轨道上令 $f$ 取正，定义
$$
 \begin{aligned}
 c &=f/K,\qquad z=-(\log c)',\qquad
 Y=r^{-3}\int_r^\infty s^2 f(s)\,ds,\qquad u=f/Y,\\
 p&=-(\log(rK))',\qquad w=\frac{f^2}{KV}=\frac{r^6 b(r)}C-1.
 \end{aligned}
$$
这些量中 $z,u,p,w$ 是归一后连续的标量读数。$z>0$ 用[热混合稿第 3 节](drift.md)的严格符号，$p>0$ 由正质量谱。其余正性显然。所有归一读数在轨道闭包上均有共同正下盖和上盖，尾积分按滑动幂一致控制。

[热混合 (5)](drift.md)给 $V'=3c'Y$，所以 (1) 迫使 $6V=3 z c Y$。利用 $Y'=-3Y-f$ 以及 $c'/c=-z$ 得到
$$
  w=\frac{2u}{z},\qquad z'=z(z+u-3),\qquad
  u'=u(2+u-p-z),\qquad p=5-2z-(\log w)' .                          \tag{3}
$$
特别，
$$
          \frac1{z(t)}=\frac13+\frac12
                       \int_0^\infty e^{-3s}w(t+s)\,ds .           \tag{4}
$$
这是 $(1/z)'=3/z-1-w/2$ 的有界解。故 $0<z<3$。

## 3　二阶与三阶反射矩

对固定轨道取[热混合 (7)](drift.md)的正矩阵质量谱，按 $e^{-rm}$ 加权。以下配对由该测度给出，$x=rm$ 作乘法，$e_\Theta,e_\epsilon$ 是两列常基。取正交单位向量
$$
     \psi=\frac{e_\Theta-c e_\epsilon}{\sqrt{r V}},
        \qquad \xi=\frac{e_\epsilon}{\sqrt{r K}} .
$$
设 $M_j$ 是 $\psi,\xi$ 对 $x^j$ 的矩阵，$k=z\sqrt w$，$a=k^2=2zu$。由 (1)、(3)，列向量求导时有
$$
          \psi'=\tfrac52\psi+k\xi,\qquad \xi'=\tfrac p2\xi .
$$
所以对 $D=\begin{pmatrix}5/2&0\\ k&p/2\end{pmatrix}$ 有
$$
       M_{j+1}=jM_j+D^\top M_j+M_j D-M_j' .
$$
由 $M_0=I,\ k'/k=u-(p+1)/2$ 直接得
$$
 \begin{aligned}
   M_1&=\begin{pmatrix}5&k\\k&p\end{pmatrix},\\
   M_2-M_1^2&=
        \begin{pmatrix}
              5+a&k(p-1-u)\\ k(p-1-u)&p-p'-a
        \end{pmatrix}\ \succeq 0 .
 \end{aligned}
$$
最后一式是 $x\psi,x\xi$ 在 $\psi,\xi$ 的正交补上的 Gram。特别
$$
   \boxed{\qquad 5p\ge a,\qquad
            p-p'\ge a+\frac{a}{5+a}(p-1-u)^2 .\qquad}              \tag{5}
$$
$M_3$ 首元中不再需要 $p'$，得 $210+a(24+6p-6u)$。于是
$$
   \begin{pmatrix}
        5&k&30+2a\\
        k&p&k(4+2p-u)\\
        30+2a&k(4+2p-u)&210+a(24+6p-6u)
   \end{pmatrix}\succeq0                                           \tag{6}
$$
由 $x^{1/2}(\psi,\xi,x\psi)$ 的 Gram 得到。等价地，在保留其它主子式后，行列式条件是
$$
     10p^2a+p(-2a^2-10au+40a+150)
                  +2a^2u-8a^2-5au^2-20au-50a\ge0 .
$$
这些推论仅用能量谱二点。式 (5) 中把下项直接舍去也能推出 (2)。

## 4　振幅下限

在轨道闭包上取任一连续伸缩不变概率，记平均为横线，$\alpha=\overline z$。热滑动幂给 $1<\overline p<3$，故由 (3)，
$$
           1<\alpha<2,\qquad\overline p=5-2\alpha,
           \qquad\overline u=3-\alpha.
$$
平均 (5)，再由 $zu=z'+3z-z^2$，有
$$
            \overline{z^2}\ \ge\ 4\alpha-\tfrac52+
                      \tfrac12\,\overline{\frac{a}{5+a}(p-1-u)^2}.
                                                                    \tag{7}
$$
记 $l,h$ 为 $z$ 在轨道闭包上的最小、最大值。$0<l<1<h<3$。具体地，由 $(z-l)(3-z)\ge0$ 得 $(3-\alpha)l\le 5/2-\alpha$，故 $l<3/4$。再用 $(z-l)(h-z)\ge0$ 和 $4-l-h>0$，
$$
              (4-l-h)\alpha\le\tfrac52-lh,\qquad
                        (1-l)(h-1)>\tfrac12 .                      \tag{8}
$$
另一方面，(4) 将两端的 $z$ 值夹在加权平均里，
$$
    \frac{\sup r^6 b(r)}{\inf r^6 b(r)}
       =\frac{1+\max w}{1+\min w}
          \ \ge \ \frac{6/l-1}{6/h-1}.
$$
置 $q=1-l$，由 (8) 有 $1/4<q<1$ 且 $h>1+1/(2q)$。故最右侧严格大于
$$
      \frac{(5+q)(2q+1)}{(1-q)(10q-1)}
                        \ \ge\ \frac{25+4\sqrt{34}}9 .
$$
后一步通分得正首项、判别式为零的二次式。若有越来越长对数窗上 (2) 不成立，移到中点取紧极限，按归一量连续性会给一条全轴上 (2) 不成立的轨道。故窗口版也成立。

(7) 说明热倾斜本身也必须剧烈变化。当前仍未排除 $p,z,u$ 同时满足 (3)、(5)、(6) 及更高阶矩约束的可能性。
