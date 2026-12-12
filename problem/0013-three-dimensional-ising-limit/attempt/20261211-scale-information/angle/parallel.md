# 不用角分离的相邻阶数比较

ising-max-04（t180），Lacia。沿用[增长测试 (2)、(6)–(9)](test.md)及所引同核倍率取等候选假设。非零非负紧支光滑体窗 $h$ 有 $\widehat h\ge0$，允许平移到该形式。不需其支撑或 Fourier 变换有任何额外的转动对称。结论仍为固定窗，不预设磁二点是齐次核。

## 必要增长

若该窗有同窗三次取等，则
$$
        \boxed{\qquad
           \liminf_{n\to\infty}
             \frac{\log\|\langle D\rangle^n h\|_2}{n^{3/2}}>0 .
                  \qquad}                                          \tag{1}
$$
例如，若在一列 $n$ 上有各方向的 $n$ 阶导数二次范数至多 $\exp(o(n^{3/2}))$，方向只需三条坐标轴，便能在所列的共同短距紧族上排除取等，三次比有一致严格差。低阶项和 $C^n$ 的换算因子不影响这一判断。

### 一段长度超过对数的近线性区

若 (1) 失败，沿相应阶数列设
$$
       F(p)=\log\int_{\mathbb R^3}|\xi|^p\widehat h(\xi)\,d\xi
                             \qquad(p>0).
$$
它光滑、凸，且 $F'(p)\to\infty$，因为 Fourier 变换非负、整且不恒零。由 Cauchy–Schwarz，$F(3n/4)\le C+\log\|\langle D\rangle^n h\|_2$ 对大 $n$ 成立。因此在 $[n/8,n/2]$ 上 $F'$ 的上盖 $L_n=F'(n/2)=o(\sqrt n)$。在此区间可以取偶整数 $p$ 及半长 $m$ 使
$$
          m/L_n\to\infty,\qquad
          F'(p+m)-F'(p-m)=o(1).
$$
确实可取 $m=\lfloor\sqrt n\rfloor$，在互不交的 $c\sqrt n$ 个候选区间上取增量最小者。

写 $s=\exp F'(p)$，将 $e^{-F(p)}|\xi|^p\widehat h(\xi)d\xi$ 按 $\xi=sv$ 换元，得概率 $\mu_s$。$s\to\infty$ 且 $m/\log s\to\infty$。两端指数矩满足
$$
        \int(|v|^m+|v|^{-m})\,d\mu_s(v)
                               \le 2\exp(o(m)).                     \tag{2}
$$
这是 $F(p\pm m)-F(p)\mp m F'(p)$ 的上盖。对任意固定 $\epsilon>0$，在 $|\log|v||\ge\epsilon$ 的区域，积分任意固定次数倍 $\log s$ 的正负幂仍比 $s$ 的任意逆幂小。对整个空间，积分次数 $C\log s$ 的正负幂则至多 $s^{o(1)}$，由 (2) 和 Hölder。这个选取不假定每个阶数都只读单一频带。

## 在一条射线附近测试

沿子列令 $\mu_s$ 弱收敛到单位球面概率，取其支撑内一枚方向 $e$。考虑点 $(e,e)$，它不在部分零动量面上。取[动量稿 (1)](symbol.md)允许实 Taylor 逼近的一个固定小邻域 $U$。对任意小的固定 $\epsilon>0$ 与 $C$，在
$$
             |\log |v||,\ |\log|w||\le\epsilon
$$
以外，将 $(1+|v|+|w|)^{C\log s}$ 对 $\mu_s\otimes\mu_s$ 积分只得任意幂小量。可先取 $\epsilon$ 足够小，再取 $2e$ 附近的固定小紧邻域 $K$，使当 $v+w\in K$ 且两半径在上述范围时必有 $(v,w)\in U$。这是单位球的严格凸性。

选非负 Gevrey 二阶函数 $G$ 支在 $K$，在 $2e$ 附近为一。取 $P_{s,A}$ 为符号差 $D_s$ 在 $(e,e)$ 的 $\lfloor A\log s\rfloor$ 次 Taylor 多项式，任意固定 $A>0$。有
$$
   \sup_U|D_s-P_{s,A}|\le C s^{-c A},\qquad
       |P_{s,A}|\le C[C(1+|v|+|w|)]^{A\log s}.
$$
故由 (2) 满足增长测试 (6)，用该稿 (2) 的精确零式后果，得
$$
     \int_U G(v+w) W_6 D_s^2\,d\mu_s(v)d\mu_s(w)
                               \le C s^{-c A}+O_B(s^{-B}) .
$$
$U$ 外费用已由两半径的尾部控制。取 $(e,e)$ 的固定小闭邻域使 $G=1,\ W_6\ge c_0>0$。因 $e$ 在极限支撑中，该邻域的乘积测度有固定正下盖。用增长测试 (9)，再选 $A,B$ 足够大，得到矛盾。

### 增量版

同一证明还给出，固定一个取等窗后，存在 $C<\infty,\epsilon>0$，对每个充分大的偶整数 $p$ 置 $d_p=C F'(p)$，则
$$
           d_p\ge p/2\quad\text{或}\quad
           F'(p+d_p)-F'(p-d_p)\ge\epsilon .                         \tag{3}
$$
否则可取 $C\to\infty,\ \epsilon\downarrow0$ 的违例序列，直接得到 (2) 所需的区间。这条必要条件只约束相邻阶数的对数矩增长，不能从 $\widehat h\ge0$ 自身排除更快增长。
