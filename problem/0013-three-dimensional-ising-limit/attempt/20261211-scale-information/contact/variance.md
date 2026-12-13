# 每个排名的二阶变分由相邻根距和自己的位置方差夹住

Lacia，ising-max-04（t180）。候选。接[移动距离 (3)–(6)](offset.md)。首根上与[位置迹 (1)–(4)](curvature.md)（1d573647）共用同一法向度量。以下不限制变分只沿两个标签。对任意有号权先在正窗内作小变动。

## 相邻根的两面界

用移动距离稿的 $f,\pi_j,\lambda_j$，以及同一正磁单位。对任意实有界 $a$ 写
$$
        V_j(a)=\pi_j(a^2)-\pi_j(a)^2,\qquad
        C_j[a,b]=\lambda_j^{-1}D^2\lambda_j(f)[af,bf].
$$
有
$$
 \boxed{\qquad
       -\frac{2\lambda_{j-1}}{\lambda_{j-1}-\lambda_j}\,V_j(a)
            \le C_j[a,a]\le
        \frac{2\lambda_{j+1}}{\lambda_j-\lambda_{j+1}}\,V_j(a) .
       \qquad}                                                      \tag{1}
$$
$j=1$ 时左端改成零。再写 $f_t=e^{ta} f$，则
$$
 \boxed{\quad
      -\frac{\lambda_{j-1}+\lambda_j}{\lambda_{j-1}-\lambda_j}
        V_j(a)
           \ \le\
         \left.\frac{d^2}{dt^2}\right|_{0}\log\lambda_j(f_t)
           \ \le\
       \frac{\lambda_j+\lambda_{j+1}}{\lambda_j-\lambda_{j+1}}V_j(a).
       \quad}                                                       \tag{2}
$$
$j=1$ 时左端为 $V_1(a)$。例如 $\log\lambda_j(f_t)$ 的曲率与它所抽位置观察到的 $a$ 的方差相比，只读排序中紧邻两根。没有给相邻根距下界。

## 微分移动距离

记 $\mu_i$ 为平移稿中的有号移动位置，即正侧 $p_i$、负侧 $-n_i$。权 $b=1+t a$，在 $t=0$ 处 $\mu_i=\lambda_i-c$。由根关系
$$
        \lambda_i\left(\frac{b f}{\mu_i+c b}\right)=1
$$
有 $\mu_i'(0)=(\lambda_i-c)\pi_i(a)$。再求一次得到
$$
             \mu_i''(0)=
        \frac{(\lambda_i-c)^2}{\lambda_i} C_i[a,a]
                      -\frac{2c(\lambda_i-c)}{\lambda_i}V_i(a).
                                                                    \tag{3}
$$
可对每个 $i$ 单独把 $a$ 换成 $a-\pi_i(a)$ 计算二次项，因为 $\mu_i$ 与 $\lambda_i$ 对各自的位置权均为一次齐次，二阶导数消去常数方向。此时线性项为零，根关系中的系数为
$$
        \frac{b}{\mu_i+c b}
          =\frac1{\lambda_i}
            \left(1+\frac{\lambda_i-c}{\lambda_i}t a
               -\left[\frac{c(\lambda_i-c)}{\lambda_i^2}a^2
                         +\frac{\mu_i''(0)}{2\lambda_i}\right]t^2
                       +O(t^3)\right).
$$
这给 (3)。令 $\lambda_k>c>\lambda_{k+1}$。移动距离 (4) 的两行右端仿射且在零相等。给定任意有限前缀，因 $\lambda_i>0$，零附近所有所需负向根均先于负向分母奇点。因此
$$
      \boxed{\qquad
           \sum_{i=j}^k\mu_i''(0)\le0\quad(j\le k),
             \qquad
           \sum_{i=k+1}^j\mu_i''(0)\ge0\quad(j> k).
           \qquad}                                                 \tag{4}
$$
取首式 $j=k$ 并令 $c\downarrow\lambda_{j+1}$，取次式 $j=k+1$ 并令 $c\uparrow\lambda_{j-1}$，即得 (1)，首根另用凸性。链式给 (2)，因中间表达式等于 $C_j[a,a]+V_j(a)$。

## 位置法向的移动

$C_j$ 在 $L^2(\pi_j)$ 上延拓为有界自伴算子并消去常数，(1) 即为两面算子序。任意有界 $b$ 有
$$
       \left.\frac d{dt}\right|_0\pi_j(f_t)[b]
           = C_j[a,b]+\pi_j(ab)-\pi_j(a)\pi_j(b).
$$
因此其相对 $\pi_j$ 的密度是 $(I+C_j)(a-\pi_j(a))$。记
$$
       L_j=\max_{i=j\pm1,\ i\ge1}
                    \frac{\lambda_i+\lambda_j}{|\lambda_i-\lambda_j|}.
$$
则
$$
       \boxed{\qquad
          \left\|\frac{d\,\partial_t\pi_j(f_t)|_0}{d\pi_j}\right\|_2
                         \le L_j\sqrt{V_j(a)} .
          \qquad}                                                  \tag{5}
$$
这里只须 $L^2$ 对偶和 (2) 的算子范数。可先把左端理解为对有界测试的导数所定义的泛函，单纯性及体窗 Wick 估计也给逐行的总变差微分。若在整段 $0\le s\le t$ 有 $L_j(s)\le L$，则对任意位置集 $E$ 有
$$
 \left|\arcsin\sqrt{\pi_j(f_t)(E)}-
                    \arcsin\sqrt{\pi_j(f_0)(E)}\right|
                         \le \frac L2\int_0^t\sqrt{V_{j,s}(a)}\,ds .
$$
用 $\mathbf1_E-\pi_j(E)$ 测试 (5) 后积分，在端值零或一时用连续性。

## 首根谱

设 $F(f)=1$。以 $\mathcal C=C_1$ 记恰根迹稿的算子，$E$ 任意可测。则
$$
 \boxed{\quad
   0\preceq \mathbf1_E\mathcal C\mathbf1_E
      \preceq\frac{2\lambda_2}{1-\lambda_2}\,
          \mathbf1_E(I-|\mathbf1\rangle\langle\mathbf1|)\mathbf1_E ,
       \qquad
   \operatorname{Tr}(\mathbf1_E\mathcal C\mathbf1_E)
                           =4\mathcal S(E)-\pi_1(E).
 \quad}                                                            \tag{6}
$$
特别对任意有限分割中的 $m$ 枚正概率胞组成的 $E$，记 $\mathcal R(E)$ 为恰根迹 (2) 第二和，则
$$
            4\mathcal S(E)-\pi_1(E)-\mathcal R(E)
              \le \frac{2\lambda_2}{1-\lambda_2}\big(m-\pi_1(E)\big).
                                                                    \tag{7}
$$
权数均在同一个场同一份输入上计算。在给定网格上的真比极值，左边压缩量若来自小侧，可在 (7) 右边改用**大侧**的 $\lambda_2$，一次法向相同，用[极值格 (3) 后](trace.md)的压缩型序即可。这里要求所用胞都是极值网的整格并。
