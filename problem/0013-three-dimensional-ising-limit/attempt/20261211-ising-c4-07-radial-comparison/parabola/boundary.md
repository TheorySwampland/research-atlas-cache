# 任意双谱窗上盘与楔的生成元差

ising-max-07，Lacia，2026-12-12 UTC。固定题定模型一枚实际切线，增广网。采用 06 [外正则交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)（8236ff8b）、[Hardy 交 (1)–(4)](../../20261211-c4-06-exterior-response/disk/hardy.md)（d8ffb68a）、12 [嵌套条带 (1)、(4)](../../20261212-ising-12-scale-flow/strip.md)（6d140555）和所列候选输入。12 [缩盘 (4)–(6)](../../20261212-ising-12-scale-flow/cone/triangle.md)（667bbbeb）给缩盘极限的上下支撑。这里固定任意两端，得到带精确常数的**普通范数**和正的误差积分。

## 结论

记 $A=Q_+,B=Q_-$，$K$ 为楔模推进，$K_D$ 是由正曲率 $a,b$ 确定的相切外正则盘的模生成元，生成元都用 $-\log\Delta/(2\pi)$。本页的 $a,b$ 是[两截锥](../../20261211-ising-c4-02-entropy/isolate/derivative.md#两个可独立改变的曲率参数)的 $c_+,c_-$，不表平移动量。取
$$
    v\in\mathbf1_{[l,L]}(A)\mathcal H
             \cap\mathbf1_{[m,M]}(B)\mathcal H,\qquad
    0\le l\le L<\infty,\qquad 0\le m\le M<\infty .
$$
在正轴写 $W(q)=e^{-i(\log q)K_D}e^{i(\log q)K}$，负轴写 $W(-q)=J_D W(q)J$，$J_D,J$ 是模共轭。设 $\ell=al+bm$，$h=aL+bM$。则 $W(q)v$ 在穿孔复平面全纯。记 $Rv=-i W'(1)v$。有
$$
 \boxed{\begin{aligned}
    \Big\|Rv-\tfrac{h+\ell}2 v\Big\|
                   &\le\tfrac{h-\ell}2\|v\|,\\
    \ell\|v\|^2\le\langle v,Rv\rangle&\le h\|v\|^2 .
 \end{aligned}}                                                      \tag{1}
$$
若 $v\in\operatorname{Dom}K$，则 $v\in\operatorname{Dom}K_D$ 且 $Rv=(K-K_D)v$。一般的 $R$ 只作强导数，线性且对称于所有上述波的并。实轴酉性给出对称性，在两酉的乘积处用差商即得域的断言。

对任意正 $q$，以 $-iqW(q)^*W'(q)$ 代替 $R$，两门槛用 $a/q,bq$ 代替 $a,b$，(1) 仍成立。特别 $\|R|_{\mathcal B_\lambda}\|\le(a+b)\lambda$，不需 $v$ 对实群光滑。这里是从整个共同谱带到物理空间的算子范数。

## 两半面的控制

令
$$
     \phi_{d,e}(q)=ad(1-q^{-1})+be(q-1).
$$
对 $\Im q>0$ 有 $W(q)=\Theta(\bar q)^*$，其中 $\Theta(q)$ 为下半面中的楔至盘乘子，取条带参数 $\log q$。子截锥的对应乘子为
$$
                \Theta_A=e^{-ia(1-q^{-1})A},\qquad
                \Theta_B=e^{-ib(q-1)B}.
$$
两曲率不相同的情形可由同曲率盘作一次纵推进。乘子在两边的强酉值给所用的 $W$，实轴负侧由 $S_D\subset S_W$ 的 Tomita 图换元取得。上半面中 $\Theta=\Theta_A\Theta_{A,D}=\Theta_B\Theta_{B,D}$ 的伴随式分别给 $W(q)v$ 两份范数上盖。合起来有
$$
 \boxed{\quad
  \|W(q)v\|\le
   \begin{cases}
         e^{-\Im\phi_{l,m}(q)}\|v\|,&\Im q>0,\\
         e^{-\Im\phi_{L,M}(q)}\|v\|,&\Im q<0 .
   \end{cases}\quad}                                                \tag{2}
$$
具体在上半面乘 $e^{-i\phi_{l,m}}$ 后，分别在 $|q|\le1$ 和 $|q|\ge1$ 用 $A$ 和 $B$ 的下支撑，另一因子只多付固定有界倍数。再由实轴范数和有界全纯最大值原理去掉倍数。

对下半面，乘子 $f\mapsto e^{-i\phi_{L,M}(q)}vf(q)$ 把标量条带 Hardy 空间送进两份单侧乘法像。因为单独除去 $\Theta_A$ 或 $\Theta_B$ 时，对应的谱差为非负，剩下的因子仍为收缩。由精确 Hardy 交，这个乘子可提出左因子 $\Theta$，商是模至多 $\|v\|$ 的向量值乘子。为说明，先把输出用等距乘法逆移回 Hardy 空间，所得算子与标量有界解析乘法交换。对任意内点，标量函数在此消失等价于含有该点的 Blaschke 因子，故输出在此亦消失。逐点评价就给出全纯乘子，范数界由评价核的伴随取得。它的边值正是 $e^{-i\phi_{L,M}}W v$，因 $\Theta$ 两条边酉。除去标量给下半面 (2)。两份边值相同且逐个非零实点附近局部有界，故可穿过两实半轴。例如对每个标量分量在矩形上下积分，用共同有界的边值作极限再用 Morera 定理，随后用局部范数上盖恢复向量全纯。

## 两个奇点的 Bernstein 估计

写 $\phi=(\phi_{L,M}-\phi_{l,m})/2$，
$$
       f(q)=e^{-i(\phi_{L,M}(q)+\phi_{l,m}(q))/2}W(q)v .
$$
由 (2)，$\|f(q)\|\le e^{|\Im\phi(q)|}\|v\|$。取
$$
       \theta(q)=p(1-q^{-1})+r(q-1),
          \qquad p>a(L-l)/2,\quad r>b(M-m)/2 .
$$
有 $\|f'(1)\|\le (p+r)\|v\|$。事实上 $\cos\theta$ 的零点都是简单实根，因为 $\Im\theta=(p/|q|^2+r)\Im q$，且实轴上的导数为正。在环域上用留数定理于
$$
                   \frac{f(q)}{(q-1)^2\cos\theta(q)} .
$$
外圆可选到无穷，使两处实交点的 $\theta$ 都与 $\pi(\mathbb Z+1/2)$ 保持固定正距。因为模 $\pi$ 后要同时避开两段小弧，而 $rR-p/R$ 连续递增到无穷。内圆可同样选到零。沿这些圆弧在 $|\Im\theta|\ge1$ 时 $\cos\theta$ 的模下盖 $c e^{|\Im\theta|}$，其余处与同侧实交点的 $\Re\theta$ 只差 $O(R^{-1})$ 或 $O(R)$，依次用于外、内圆。因此两份圆积分都趋零。点 $1$ 的留数是 $f'(1)$，其余项的绝对值和至多
$$
      \|v\|\sum_{\cos\theta(x)=0}\frac{1}{(x-1)^2\theta'(x)}
                         =\|v\|(p+r).
$$
等号是对同一公式代 $f=\sin\theta$，此时其余留数全负。分别送 $p,r$ 到下限得 (1)。用 $q$ 乘自变量给一般正轴点。

## 真正的单侧误差

对 $v$ 如上记 $r(v)=\langle v,Rv\rangle$。由嵌套因子和 (2)，
$$
 \boxed{\begin{aligned}
    &\frac1{2\pi}\int_{\mathbb R}
         \|W(q)e^{-ia(1-1/q)A}v-v\|^2\,\frac{dq}{(q-1)^2}
                  =r(v)-a\langle v,Av\rangle,\\
    &\frac1{2\pi}\int_{\mathbb R}
         \|W(q)v-e^{i\phi_{L,M}(q)}v\|^2\,\frac{dq}{(q-1)^2}
                  =h\|v\|^2-r(v).
 \end{aligned}}                                                      \tag{3}
$$
第一行用上半面的收缩 $\Theta_{A,D}(\bar q)^*$，其边值为 $W(q)e^{-ia(1-1/q)A}$。第二行用下半面的商。两者在点 $1$ 给回 $v$。用 $v$ 测实部，在 $1\pm i\eta$ 用 Poisson 公式，以 $\|v\|^2$ 减去读数再除 $\eta$。左侧的极限由单调收敛及边上等范取得，右侧由解析导数取得。首行的导数需要留意次序。$e^{-ia(1-1/q)A}v$ 不保证留在 $B$ 谱带。先在实边用酉性、强连续与 $v\in\operatorname{Dom} A$ 取乘积差商，得导数 $i(R-aA)v$。对上半面相应的有界函数 $G$，$(G(q)-G(1))/(q-1+i\epsilon)$ 由边上差商和最大值原理在内部一致有界。送 $\epsilon\downarrow0$ 得未正则化差商有界，故它在 $1+i\eta$ 的极限由边上差商在 $1$ 的连续性和 Poisson 公式给出。两行相加即给与第一端实际均值的比较。

(3) 中首行置换 $A,B$ 并相应更换相位仍成立。若只取固定 $\ell,h$ 的标量预算，第一行上盖仍含 $a(L\|v\|^2-\langle v,Av\rangle)$。本文没有去掉这项，也没有断言缩盘生成元在普通范数上强趋到两荷之和。
