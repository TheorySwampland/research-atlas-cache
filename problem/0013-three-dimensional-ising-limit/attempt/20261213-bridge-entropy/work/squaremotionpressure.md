# 两次伸缩由同一条原格作用曲线模拟

## 1　实际有限变形

沿用[四接触 (1)](squaremotion.md)的全部假设及记号，特别只在简单周期分支内。另用[格压 (5)](periodflowpressure.md)及其候选输入。本稿为纸面候选。

给定实 $f\in C_c^\infty(\mathbb R^3)$，置
$$
  R=e^u,\qquad h_x=R^{d-3}f(x/R),\qquad
  W=\exp\Big(\sum_x h_x\sigma_x\Big),\qquad Z=\langle W\rangle,\quad
  H=\log Z,\qquad \mu_h A=\langle W A\rangle/Z.
$$
取实光滑截断 $\chi$ 在单位球恒一、二倍球外恒零。以[格压第 4 节](periodflowpressure.md)的零条件均值读数 $U$ 及四接触常数定义
$$
 \begin{aligned}
   K&=q_E E+(q_F-3)F+q_\sigma U,\\
   S_L&=\sum_x\chi(x/L)F(x),\qquad
   K_L=\sum_x\chi(x/L)^2 K(x),\\
   H_L(t)&=\log\frac{\langle W\exp(tS_L-t^2K_L/2)\rangle}
                         {\langle \exp(tS_L-t^2K_L/2)\rangle}.
 \end{aligned}                                                     \tag{1}
$$
$\chi$ 不依赖源。$F,K$ 为同一对有限支撑、平移复制的读数，均不依赖 $L,R,f$。在每个有限 $L$ 时 (1) 是真实正概率变形，允许引入多体耦合。

**结论。** 存在 $\rho>0$ 使
$$
 \boxed{\qquad
 \lim_{L\to\infty}\left.\partial_t^j H_L(t)\right|_{t=0}
             =\partial_u^j H+O(R^{-\rho}),\qquad j=1,2 .
 \qquad}                                                          \tag{2}
$$
先取导数再移除空间截断。未假定固定非零 $t$ 时仍临界。对数二阶导数左端具体为
$$
              A_R(f)=\lim_{L\to\infty}
                 \{\operatorname{Var}_{h} S_L
                    -\operatorname{Var}_{0} S_L-\mu_h K_L\}.       \tag{3}
$$
不能把三个极限分别取。结论在固定有限维实光滑紧支窗族的紧集上一致。下文证明时只须实场。

[裸点 (4)–(5)](flowpoint.md)给出一次累计有界和二次累计严格增长的并存。本稿把后二者之差转为**同一微观作用的一次方差比较**。符号的精确要求在第 5 节。

## 2　先在一个固定点周围求和

记 $a_y=\langle W F(y)\rangle$，$\mathcal G f(z)=(d-3)f(z)-z\cdot\nabla f(z)$，$D$ 表对连续源的方向微分，$D_h$ 表对格磁表的微分。用 $Y=|y|_\infty$，取固定大 $C_1$ 使 $Y>C_1R$ 时磁表支撑包含在 $Y/20$ 盒内。由磁接触和全偶上盖，对 $b=d_->1$ 有
$$
 |a_y|\lesssim
   \begin{cases}R^{-3},&Y\le C_1 R,\\
            Y^{-3}(R/Y)^b,&Y>C_1 R.
   \end{cases}                                                    \tag{4}
$$
远处用 $W$ 的翻号偶部减去 $Z$，从源支撑盒传到小比例 $Y$，取 $C(R/Y)^b$，在 $y$ 端另取 $C Y^{-3}$。这里磁权的二次范数由次高斯界控制。下文反复使用相同的分离方法，含变号源也成立。任意固定阶源微分在远端仍有 (4) 上盖，因为微分后的权有同样二次界。在近端，沿一致光滑紧支方向，(4) 对任意固定阶导数至多损失 $R^\epsilon$，$\epsilon>0$ 可任取。由任意高阶导数的 $O(1)$ 粗界，像[四接触第 3 节](squaremotion.md)那样在实轴插值即可。

对固定 $y$，
$$
 \begin{split}
  \sum_x\langle W F(x)F(y)\rangle
     ={}&-\sum_x(x-y)\cdot\langle W J^h(x) F(y)\rangle\\
        &+D_h a_y[(d-3)h-x\cdot\delta h+y\cdot\delta h].
 \end{split}                                                      \tag{5}
$$
在 $x$ 中分部求和即得。远处 $F(x)$ 预测为 $O(|x|^{-3})$，另一端先居中取全偶臂，故左边绝对可和，$T$ 的边界项也趋于零。右边的第一和由 $J$ 的严格余幂在无穷远绝对收敛。

在 (5) 的第一和，对 $Y\le C_1R$ 取 $r\asymp R$ 的二幂，对 $Y>C_1R$ 取 $r\asymp Y$ 且 $r\le Y/4$ 的二幂。用[四接触 (1)](squaremotion.md)处理 $|x-y|_\infty\le r/C_*$ 的近项，得到
$$
  q_0 Z+q_E\langle W E(y)\rangle+q_F a_y
        +q_\sigma h_y\langle W\sigma_y\rangle+e_y .
$$
所有点的 $|e_y|$ 加和为 $O(R^{-\eta})$。

其余散度项也有绝对总界 $O(R^{-\eta'})$，这里给出远处力臂的细节。对 $Y\le C_1R$，距离在 $R$ 的固定倍内时，两端各投到互离的小比例 $R$ 盒，乘体积及力臂后每 $y$ 至多 $C R^{-3-\eta}$。更远按距离 $l\gg R$ 分档，$x$ 端改用小比例 $l$ 盒，得 $C R^{-3}l^{-\eta}$。对 $Y>C_1R$，若 $|x|_\infty\gtrsim Y$，用相同方法以 $Y$ 代替 $R$，两端的盒都可避开磁支撑，费用至多 $C Y^{-3-\eta}$。

最后令 $|x|_\infty$ 小于充分小的固定倍 $Y$，按 $l=\max(C_2 R,|x|_\infty)$ 分二幂档，其中 $C_2$ 大于磁支撑半径倍数的四倍，$C_1$ 可取得更大。将 $W J^h(x)$ 的翻号偶部预测到以原点为心的固定倍 $l$ 壁，二次范数至多 $C l^{-4-\eta}$。确实在 $x$ 处先取小比例 $l$ 盒用磁接触稿，首档磁表满足所需上盖，以后各档盒中无场。余下权由条件期望 $\langle W\mid\text{外壁}\rangle$ 的二次界控制，翻号平均不增范数。减去常数不影响与 $F(y)$ 配对，故再传到小比例 $Y$ 壁可取 $C(l/Y)^b$。$y$ 端另付 $C Y^{-3}$。合计每 $y$ 的这一档至多
$$
             C Y^{-2} l^{-1-\eta}(l/Y)^b .
$$
先按 $Y\gtrsim l$ 的二幂档加，费用至多 $C l^{-\eta}$，这里恰用 $b>1$。再加 $l\gtrsim R$ 即得所称严格余幂。

## 3　总和与平移项

在 (5) 最后一行把前两项换成 $D a_y[\mathcal G f]$，把后一项换成 $y\cdot\delta a_y$。前者的源误差为 $O(R^{-2})$ 倍的一致光滑紧支窗，后者由精确平移
$$
                  a_{y\pm e_j}(h)=a_y(h(\cdot\pm e_j))
$$
作一阶 Taylor 展开，误差为 $O(Y/R^2)$ 乘 (4) 的导数上盖。近处总费用 $O(R^{-1+\epsilon})$，远处总费用 $O(R^{-1})$，仍用 $b>1$。同一估计给平移项绝对可和。由 (4) 分部求和得 $\sum_y y\cdot\delta a_y=-3\sum_y a_y$。这解释了 (1) 里 $q_F-3$ 的 $-3$。

按[格压第 4 节](periodflowpressure.md)，$\sum_y h_y\langle W\sigma_y\rangle$ 可用 $\sum_y\langle W U(y)\rangle$ 代替，代价 $O(R^{-\rho})$。后者在磁表外严格为零。再由该稿 (5) 及其一次源导数，
$$
       \sum_y a_y=\partial_u Z+O(R^{-\rho}),\qquad
       D\sum_y a_y[\mathcal G f]=\partial_u^2 Z+O(R^{-\rho}),
$$
因为 $f\mapsto e^{(d-3)s}f(e^{-s}\cdot)$ 就是 $u\mapsto u+s$。合起来有
$$
 \boxed{\quad
  \sum_y\left\{\sum_x\langle W F(x)F(y)\rangle
                      -q_0Z-\langle W K(y)\rangle\right\}
            =\partial_u^2 Z+O(R^{-\rho}) .
 \quad}                                                           \tag{6}
$$
按所示次序，内和与外层大括号各自绝对可和。尚不能据此交换两重格和。

## 4　恢复真正的方差

固定 $R,f$ 后送 $L\to\infty$，下文常数可依赖 $R,f$。置 $w_x=\chi(x/L)$，
$C(x,y)=\langle(W-Z)F(x)F(y)\rangle$。用[四接触 (2)](squaremotion.md)，(6) 的大括号即 $\sum_x C(x,y)-\langle W K(y)\rangle$。将它乘 $w_y^2$ 求和，极限由绝对可和给出。要得到 (1) 的平方只须证明
$$
                 \sum_{x,y}|w_y(w_x-w_y) C(x,y)|=o_L(1).           \tag{7}
$$

若 $|x-y|_\infty\le cL$，$c>0$ 充分小，有贡献时 $|x|_\infty,|y|_\infty\asymp L$。按 $l=1\vee|x-y|_\infty$ 分档。先将 $F(x)F(y)$ 投到包住二者的固定倍 $l$ 壁，范数至多 $C l^{-6}$，有限小距离用有界性。居中传到小比例 $L$，另一端用 $W-Z$ 的偶部，得
$$
              |C(x,y)|\lesssim_R l^{-6}(l/L)^b L^{-b}.
$$
$|w_x-w_y|\lesssim l/L$。乘 $C L^3l^3$ 后按二幂相加，因 $1<b<2$，总费用 $O_R(L^{2-2b})$。

余下有 $|y|_\infty\lesssim L$，$|x-y|_\infty>cL$。令 $D$ 为两点离原点的较大距离，$s$ 为较小距离与一个固定大倍 $R$ 的最大值。于是 $D\gtrsim L$，两点相距至少 $c'D$。若 $s$ 与 $D$ 可比，三盒分离直接给 $C_R D^{-6-b}$。若 $s\ll D$，在近原点的一侧先合并 $(W-Z)_{\rm even}$ 和该侧的 $F$，投到固定倍 $s$ 壁，得 $C_R s^{-3-b}$，来自各自的预测，首档可用有限常数。居中再传到小比例 $D$，与远点预测相乘得
$$
             |C(x,y)|\lesssim_R s^{-3-b}(s/D)^b D^{-3}.
$$
每档至多 $C D^3s^3$ 对，故总费用 $O_R(L^{-b}\log(2L))$。这证明 (7)。

现在 (6) 左边等于
$$
               \lim_{L\to\infty}
                 \{\langle(W-Z) S_L^2\rangle-\langle W K_L\rangle\}.
$$
除以 $Z$ 再减去 $(\sum_y a_y/Z)^2$ 即得 (2)–(3)。一次式由绝对收敛和[格压 (5)](periodflowpressure.md)直接给出。整个过程没有对易感量作未说明的无限体积减法。

## 5　必须出现的方差亏损

令 $B_R=\lim_{L\to\infty}\mu_h S_L$。对任意充分大的 $u_0$、$v\ge u_0$，
$$
 \begin{aligned}
      \int_{u_0}^v A_{e^u}(f)\,du
           &= [\partial_u H]_{u_0}^v+O(e^{-\rho u_0}),\\
      \int_{u_0}^v Z A_{e^u}(f)\,du
           &= [\partial_u Z]_{u_0}^v
                 -\int_{u_0}^v Z B_{e^u}^2\,du+O(e^{-\rho u_0}).
 \end{aligned}                                                    \tag{8}
$$
这是 (2) 及 $\partial_u^2 Z=Z(\partial_u^2 H+(\partial_u H)^2)$。两个端点项有界，源的尺度导数仍是固定光滑紧支窗。记 $H_*(s,f)$ 为[格压第 4 节](periodflowpressure.md)的真实幅度周期极限，周期 $P$。同一节的一阶收敛与 (8) 给
$$
 \lim_{v\to\infty}\frac1v\int_{u_0}^v Z A_{e^u}(f)\,du
      =-\frac1P\int_0^P e^{H_*(s,f)}
                         |\partial_s H_*(s,f)|^2\,ds.               \tag{9}
$$
至少一枚非负窗使右边严格负，且可乘任意充分小的正数。确实有两个相位的该窗母函数不同，两者关于窗振幅的解析差在原点附近除原点外不再消失。

由此真空与加场方差的相减，在扣掉同一枚固定局部读数后，必须有两种不同的累计行为。无权积分有界，乘一次实际配分函数比后的积分却向负方向线性发散。若能在原格证明所有小非负窗加权亏损至多次线性，即可排除这个分支。上述论证还没有这样的下界。有限 $L$ 的两个方差各自非负，对差值没有给定方向。$K_L$ 也包含热项，割去它会破坏 (7) 所需的空间极限。特别不能用单纯的压力凸性替代缺少的不等式。
