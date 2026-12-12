# 实虚两轴相位的不等式和正实场的一切奇阶

本端 ising-c4-09。有限零场铁磁图加非负实场 $h$。对任意非负窗 $v$，写
$$
     M=E_h\sigma(v),\qquad D=-\kappa_{3,h}(\sigma(v)),\qquad
     F=F(v),\qquad B=F^h(v).
$$
$F$ 为零场首根倒数，$B$ 为[加鬼首根倒数](ghost.md)。$\phi(h,v)$ 为 $Z(h+\mathrm i v)$ 的相位，从零连续提升。由 GHS 和删鬼，$D\ge0,\ 0\le F\le B$。下述绝对常数不依赖几何、场及图。

## 结论

有某 $C\ge1$ 使对每个整数 $k\ge1$，
$$
 \boxed{\quad
    |\kappa_{2k+1,h}(\sigma(v))|\le
                      (2k+1)!\,C^{2k+1}D B^{2k-2}.
    \quad}                                                         \tag{1}
$$
更重要的是有 $c_0>0$ 使
$$
 \boxed{\qquad
    c_0 D\le \phi(h,v)-M\le C_0 D
                    \qquad(B<1,\ F\le1/4).
    \qquad}                                                        \tag{2}
$$
上盖不退化于 $B\uparrow1$。下盖可在 $B<1$ 的全部情形使用。在 [加鬼稿 (3)](ghost.md) 中系数由 $M$ 控制，$D$ 远小于 $M$ 时 (1) 有不同用途。若 $D=0$，(1) 表示全部高阶奇项消失。

## 一个解析引理

设 $f$ 在单位圆盘全纯，实系数，奇，$f'(0)=0$。写 $z=x+\mathrm i y$。要求在盘内
$$
 \begin{aligned}
        \Re f(x+\mathrm i y)&\le f(x)              &&(x\ge0),\\
        \Im f(x+\mathrm i y)&\ge \Im f(\mathrm i y)&&(y\ge0).
 \end{aligned}                                                       \tag{3}
$$
则
$$
        a_3=[z^3]f\ge0,\qquad
                  \max_{|z|\le 1/4}|f(z)|\le C a_3 .                \tag{4}
$$

先回顾沿轴的调和提升。对奇的实系数全纯函数，
$$
    H(x,Y)=\frac{\Im f(x+\mathrm i|Y|)}{|Y|},
      \qquad K(X,y)=\frac{\Re f(|X|+\mathrm i y)}{|X|}
$$
分别把 $Y$ 和 $X$ 看作三维变量，所得两函数在四维球内调和。第一式因为分子在 $y$ 方向奇，除以 $y$ 后为偶实解析，满足 $H_{xx}+H_{yy}+2H_y/y=0$，即维数三的径向公式，轴上用连续延拓。第二式同理。

设 $N=\max_{|z|\le1/4}|f(z)|$。先证 $\sup_{|z|\le1/2}|f(z)|\le C_1 N$。由 Cauchy，$H(0,Y)$ 在 $|Y|\le1/8$ 时绝对值至多 $C_2 N$。由 (3) 第二条，$H+C_2 N\ge0$ 于 $|x|<7/8,\ |Y|<1/8$，原点值恰为 $C_2 N$。沿轴用正调和函数 Harnack 不等式，在 $|x|\le3/4$ 得 $|f'(x)|=|H(x,0)|\le C_3N$。因此 $f(x)/x\le C_3N$ 于同一段。改用 (3) 第一条，$C_3N-K$ 在半径 $3/4$ 的四维球内非负调和，原点值 $C_3N$。Harnack 在半径 $5/8$ 内给 $|\Re f|\le C_4N$，由圆盘实部估计与 $f(0)=0$ 得所称 $C_1$ 上盖。

若 $f$ 不为零且首项是 $a_n z^n$，则 $n\ge3$ 为奇数。由第一条在正实轴附近得 $f''(x)\ge0$，故 $a_n>0$。若 $n\ge5$，取 $z=r e^{2\pi\mathrm i/n}$，实部正而 $1>(\cos(2\pi/n))^n$，违背第一条。因此首项必为三次。若 (4) 不成立，把反例列除以各自 $N$，由上段有局部一致收敛子列于半径 $1/2$ 的盘。极限仍满足 (3) 于该盘，内盘最大模为一，三次项却为零，矛盾。证得 (4)。

还有一个放宽。若 $f$ 在全条带 $|y|<4$ 全纯，第一条在整带成立，第二条只要求在 $0\le y<1$ 成立，则
$$
                \max_{|z|\le 3/2}|f(z)|\le C_5 a_3 .              \tag{5}
$$
仍从 (4) 的内盘开始。在 $|x|<3,\ |Y|<1/8$ 上用第二条作同一个 Harnack 估计，控制 $|x|\le5/2$ 的 $f'(x)$。再用第一条于半径 $5/2$ 的球，先控制半径二的实部，最后得到 (5)。

## 作用在两个实磁源上

固定 $h,v$，取
$$
 L(z)=\tfrac12\big[\log Z(h+zv)-\log Z(h-zv)\big],
                    \qquad f(z)=M z-L(z) .
$$
由[无零域](tube.md)，整个 $|\Im z|F<1$ 条带可取连续对数。$f$ 为奇实系数，三次系数 $D/6$。当 $x\ge0$，由 $h+xv\ge |h-xv|$ 与[实场模序](deform/modulus.md)，
$$
             \Re L(x+\mathrm i y)\ge L(x).
$$
当 $0\le y B<1$，由[相位中点上界 (3)](tube.md) 有
$$
            \Im L(x+\mathrm i y)
              =\tfrac12[\phi(h+xv,yv)+\phi(h-xv,yv)]
              \le\phi(h,yv)=\Im L(\mathrm i y).
$$
所以正好得到 (3)。先对 $B=1$ 用 (4) 及 Cauchy，再齐次化即得 (1)。若 $B=0$，把 $v$ 放大任意倍后用 (4) 即可去掉三次以上所有项。

在 $B<1,\ F\le1/4$ 时，(5) 使 $\phi(h,v)-M=-\Im f(\mathrm i)\le C_0D$。至于下盖，即使没有 $F\le1/4$，(1) 给
$$
            \phi(h,\epsilon v)-\epsilon M
                   \ge \epsilon^3 D/6-C_6 \epsilon^5 D
$$
对充分小的绝对常数 $\epsilon$ 成立。取 $\epsilon$ 使右边至少为 $\epsilon^3 D/12$。由[混合式 (5)](mixture.md) 的相位凸性，$\phi(h,v)-M$ 至少为前式左边除以 $\epsilon$。得到 (2)。

本页各式沿自由耗尽及定标格距列传至实际磁切线的固定非负光滑紧支窗，使用指数矩与两种首根收敛。上盖的端点 $F=1/4$ 可先缩小 $v$。解析引理本身也能直接作用于传完极限的 $L$。
