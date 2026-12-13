# 用分隔壁去掉零点计数中的对数损失

采用[指数变形](wick.md)、[内壁得分](wallscore.md)及其候选输入。$Q$ 是题定模型的一条尺度固定实际切线，$v$ 为任一非零实翻号偶正交群标量本征态，$1<d=E_v<2$。不要求它为热态，不假设存在非固定切线。取有界紧支实源 $f$，$O=O_v$，并写
$$
        a=3-d,\qquad p=3/a,\qquad
        F_f(t)=\mathcal Z(t f v)
$$
为[指数变形稿 (1)](wick.md)的总质量，扣除的是**完整**真空二次项。零点按重数计。以下为固定端的精确指数结论，另见对任意实际温度窗的[三阶可和性](fisherthird.md)。

## 1　结论

$F_f$ 延拓成整函数，$F_f(0)=1$，$F_f'(0)=F_f''(0)=0$。取 $\|f\|_\infty\le1$、支在单位胞中，常数与具体 $f$ 无关。设 $M_j$ 是 $\int f O$ 在每轴二等分到边长 $r=2^{-j}$ 的全部壁上的投影，精确定义为指数变形稿 (3)–(4) 的有限层增量之和，含最初外壁。写 $V_j=E_Q M_j^2$。对 $T\ge1$，取 $j$ 为使 $T2^{-ja}\le \delta$ 的最小非负整数，$\delta>0$ 为下文的固定小常数。则
$$
 \boxed{\begin{aligned}
      \log|F_f(z)|+\tfrac12 V_j\Re z^2
                               &\le C T^p && (|z|\le T),\\
      \left|\log F_f(t)+\tfrac12 V_j t^2\right|
                               &\le C T^p && (|t|\le T,\ t\in\mathbb R),\\
      N_f(T)=\#\{\xi:F_f(\xi)=0,\ |\xi|\le T\}
                               &\le C T^p,\\
       \sum_{|\xi|\le T}\xi^{-2}
                               &=-V_j+O(T^{p-2}).
 \end{aligned}}                                                     \tag{1}
$$
任意有界紧支源可通过放缩和调剂量使用同样结论。特别
$$
 \boxed{\begin{array}{ll}
     1<d<3/2:&
       \displaystyle\sum_\xi\xi^{-2}
       =-\|v\|^2\iint f(x)f(y)|x-y|^{-2d}\,dx\,dy ,
        \quad \text{绝对收敛},\\[2mm]
     d=3/2:&
       \displaystyle \lim_{T\to\infty}\frac1{\log T}
              \sum_{|\xi|\le T}\xi^{-2}
           =-\frac{8\pi}{3}\|v\|^2\int f^2 .
 \end{array}}                                                       \tag{2}
$$
任何情形都有 $p<3$。所有 $n\ge3$ 的对数导数均满足
$$
       (\log F_f)^{(n)}(0)=-(n-1)!\sum_\xi \xi^{-n},
       \qquad
       \sum_{|\xi|>T}|\xi|^{-n}\le C_n T^{p-n}.                     \tag{3}
$$
下篇[零点维数](wickorder.md)说明 $p$ 也是临界可和指数。这里没有通过指数矩把体场等价越过三半阈值。

## 2　有限层的复参数条件递推

令 $X_C$ 为边长 $r_C$ 的胞在给出自身内壁时 $M$ 所加的一步，按指数变形稿 (4) 记
$X_C=r_C^a U_C$。$U_C$ 只读本胞新旧壁，在给定本胞旧壁后居中且有共同次高斯上盖。写 $c_C=E_Q U_C^2$。同一层不同胞在给定旧壁后条件独立，跨层鞅差正交。

对胞 $C$，用 $\mathcal C_C$ 记其旧壁。令 $G_{C,n}(\lambda)$ 表给定该壁后以下指数的条件期望：
$$
 \exp\left(
     \sum_{\substack{B\text{ 为 }C\text{ 或后辈}\\
                      \operatorname{depth}_C B<n}}
     \left\{\lambda(r_B/r_C)^a U_B
          -\tfrac12\lambda^2 (r_B/r_C)^{2a} c_B\right\}\right).
$$
$n=0$ 时取一。每个有限层有整函数版本，由条件次高斯逐步积分及对紧集支配得到。记 $A_{C,n}$ 为 $\log G_{C,n}$ 在零点的二次系数。则
$$
          \|A_{C,n}\|_\infty\le C_0
                \qquad\text{与 }C,n,f\text{ 无关}.                 \tag{4}
$$
事实上以 $g_B=E_Q[U_B^2\mid\mathcal C_B]$ 记旧壁上的有界翻号偶函数，由条件鞅正交，
$$
      2 A_{C,n}
         =\sum_{B}(r_B/r_C)^{2a}
                      (E_Q[g_B\mid\mathcal C_C]-c_B).
$$
当相对边长为 $u$ 时，按距 $\partial C$ 多少个本层胞宽分带，第 $m$ 带至多 $C u^{-2}$ 枚。每枚的括号至多 $C(1+m)^{-2\alpha}$，由[偶混合 (3)](../../20261211-conformal-locality/field/base.md)，$2\alpha>1$。故该层绝对和至多 $C u^{2a-2}$，可和。这一步是在**固定父壁后**控制整个条件二次项，未给每个深层小胞付统一的常数误差。

存在 $M,\delta>0$，对每一胞及任意 $n$，
$$
    \boxed{\qquad
       \log G_{C,n}(\lambda)
             =\lambda^2 A_{C,n}+R_{C,n}(\lambda),\qquad
             \|R_{C,n}(\lambda)\|_\infty\le M|\lambda|^3
                             \quad(|\lambda|\le\delta).
    \qquad}                                                        \tag{5}
$$
对数取零点为零的解析支。证明时先忽略所有子胞余项。在给定 $\mathcal C_C$ 后，先对本次新壁积分，指数为
$$
       L=\lambda U_C-\tfrac12\lambda^2 c_C
                         +2^{-2a}\lambda^2\sum_{B\text{ 子胞}} A_{B,n-1}.
$$
由 (4) 及条件次高斯，$E(e^L\mid\mathcal C_C)$ 在统一小圆盘内距一至多 $C|\lambda|^2$，其对数等于 $\lambda^2 A_{C,n}+O(C_1|\lambda|^3)$，直接按二阶展开，$C_1$ 与 $M$ 无关。恢复子胞余项，其和 $H$ 的上确界按归纳假设至多 $q M|\lambda|^3$，$q=2^{3-3a}<1$。由
$$
     \frac{E(|e^L|\mid\mathcal C_C)}
            {|E(e^L\mid\mathcal C_C)|}\le1+C|\lambda|
$$
以及 $|e^H-1|\le e^{|H|}|H|$，对数的额外代价至多
$(1+C\delta+C M\delta^3)q M|\lambda|^3$，只要 $M\delta^3$ 充分小。先取 $M>2C_1/(1-q)$，再缩小 $\delta$ 即可同时满足归纳和不碰零。条件独立给这正是 $G_{C,n}$ 的递推。所有有限批可按可数稠密复参数和解析性选取共同版本。

## 3　任意复剂量只需有限粗层

取 $j$ 如第 1 节，$m\ge j$。将投影势的有限层配分写作
$$
   F_m(z)=E_Q\exp\{z M_m-\tfrac12 z^2 V_m\}.
$$
条件到第 $j$ 层壁，剩余因子是 $r^{-3}$ 枚 $G_{C,m-j}(z r^a)$ 的乘积。由 (4)–(5)，当 $|z|\le T$ 时绝对值至多 $\exp(C r^{-3})$。实参数时还有相反的正下盖 $\exp(-C r^{-3})$。

粗层预测本身满足
$$
    \log E_Q e^{t M_j}\le C |t| r^{-d}+C t^2 r^{3-2d}
                               \qquad(t\in\mathbb R).              \tag{6}
$$
先在全部中心用半径 $r$ 的有界球面代表，其积分绝对值至多 $C r^{-d}$。降到相邻半径 $u/2$ 时，投影给整网格后只在距网格壁不超过 $4u$ 的中心有贡献。此带可切成至多 $C r^{-1}u^{-2}$ 枚边长 $u$ 的小盒。用[条件小壳差 (4)](walltail.md)无条件版和分色，降半径前后差的次高斯参数至多 $C r^{-1/2}u^{2-d}$，投影不增此界。对 $u=r,r/2,\ldots$ 合计至多 $C r^{3/2-d}$。得 (6)。因此 $|z|\le T$ 时，
$$
       |F_m(z)e^{V_j z^2/2}|
                \le \exp(C r^{-3}+C T r^{-d}+C T^2 r^{3-2d})
                \le \exp(C' T^p).
$$
实参数反向用条件乘积的下盖及 $E_Q e^{tM_j}\ge1$。

$F_m$ 为整函数。对固定实 $t$，它趋于指数变形稿 (8) 的 $\mathcal Z(tfv)$：逐步增量已经是该稿 (4) 的截断极限，故该稿 (8) 的前缀恒等式直接适用。上式给局部一致有界性，Montel 定理及唯一性给出唯一整函数极限，得到 (1) 前两行。特别地，零至二阶 Taylor 数据不变。

## 4　圆盘内的零点

在半径 $T$ 对 $G=F_f e^{V_j z^2/2}$ 用 Jensen。二次项实部在整圆上平均为零，按 (1) 第一行得到 $N_f(T/2)\log2\le C T^p$。注意若仅对 $|F_f|$ 在整圆上用同一最大值，三半处就会多出一份 $\log T$。

避开圆周零点，对每个 $|\xi|<T$ 除去圆盘因子
$$
                     T(z-\xi)/(T^2-\bar\xi z).
$$
除尽后的函数在盘内无零。它的对数实部在圆周上的平均非负，正部平均至多 $C T^p$，故取解析对数后第 $n\ge1$ 个 Taylor 系数绝对值至多 $4 C T^{p-n}$，由实部 Fourier 系数给出。每个因子的对数系数为
$-\xi^{-n}/n+\bar\xi^n/(n T^{2n})$，后项总和为 $O(T^{p-n})$。取 $n=2$ 时 $[z^2]\log G=V_j/2$，即 (1) 末行；取 $n\ge3$ 送 $T\to\infty$ 即 (3)。有圆周零点时可先取略大半径，保持 $j$ 固定并缩小第 1 节用的 $\delta$ 一倍，或用计数界处理该圈的变化。

## 5　三半处的系数

在 $d<3/2$ 时，$V_j$ 趋于 $O(f)$ 的二次矩，由体二次积分、无接触项二点式及整树对体场的恢复。因 $p<2$，(1) 给出 (2) 第一行。$d=3/2$ 时，由增量正交，
$$
       V_j=E_Q X_\partial^2+\sum_{i=0}^{j-1}
         \sum_{\operatorname{side}(C)=2^{-i}} |C|\, E_Q U_C^2 .
$$
先将每胞的权换成胞上平均，按[局部投影差 (2)](wickread.md)和共同次高斯上盖，单位胞的二次误差在权的一次误差趋零时统一趋零。全层按胞积加权的权误差趋零，这是分割的一次逼近。对常权用[内壁稿 (2)](wallscore.md)，其二进系数实际为 $4\pi\|v\|^2\log 2$，故以上第 $i$ 层内和的极限精确为
$$
                          4\pi\|v\|^2\log 2\int f^2 .
$$
于是 $V_j=4\pi\|v\|^2\log(1/r)\int f^2+o(\log(1/r))$。联立 $j\log2=a^{-1}\log T+O(1)$ 和 (1) 得 (2) 第二行。同一计算还给实轴
$$
       \log F_f(t)=-\frac{4\pi}{3}\|v\|^2\, t^2\log |t|\int f^2
                                    +o(t^2\log |t|).
$$
全部系数只用固定端分离二点的归一化。

