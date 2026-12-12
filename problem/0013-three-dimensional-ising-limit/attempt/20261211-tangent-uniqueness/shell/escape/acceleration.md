# 在给定偏差下比较两个相邻速度

沿用[实际一步](step.md)的局部常重数、坐标及 $H$。
本页另采用共形端[两原格的混合二次公式](../../../20261211-conformal-locality/choice/drift/normal/mixed.md)。
下文 $X$ 固定，$B_X=I$。
对一条邻近参照 $Z$ 和原格 $P_s=\mu(s)$ 定义
$$
 W_Z(s)= B_Z\big(A_Z(P_{s+\tau})-A_Z(P_s)\big)^\sharp .
$$
这里 $\sharp$ 先按 $M_Z$ 的径向内积将泛函化为向量，$A_Z$ 是[无穷远单元](../../../20261211-conformal-locality/choice/drift/normal/charge.md)的线性读数。
取微观相位平均，始终用同一 $Z$ 的真输入。
该记号在固定时刻和参考场下即已确定，后面的比较窗口仅为估计时选取。
不能在同一混合公式的两项中各改用一条新的参照。

## 窗口公式

设 $s\to\infty$，$\mu(s),Z\to X$，记 $y=p(s)-F(Z)$。
取正数 $r,\epsilon$ 趋零，满足
$$
 \begin{gathered}
       |y|=O(r),\qquad s^{-3}\le\epsilon=o(r),\\
          H(s+w)\le C\epsilon\qquad (|w|\le b\,\epsilon^{-1/8})
                                                                    \tag{1}
 \end{gathered}
$$
其中 $b>0$ 固定。
则
$$
 \begin{aligned}
     W_Z(s)&=p(s+\tau)-p(s)+o(\epsilon)=O(\epsilon),\\
     W_Z(s+\tau)-W_Z(s)
             &=2\kappa\,\mathcal C_X\big(y,W_Z(s)\big)+o(r\epsilon).
                                                                    \tag{2}
 \end{aligned}
$$
若 $H(s)/\epsilon\to0$，就有 $W_Z(s)/\epsilon\to0$。
若 $H(s)/\epsilon$ 有正下界，$|W_Z(s)|/\epsilon$ 亦有正下界。

第一式和末两项都是[相邻原格 (2)、(5)](../../../20261211-conformal-locality/choice/drift/normal/window.md)及 $B_Z$ 连续性的直接结果。
对第二式，取两份格场 $P_1=P_{s+\tau}$、$P_2=P_s$。
两者相对 $Z$ 的加强范数都是 $O(r)$。
事实上使用该稿 (6) 及其后的非零性，若某份 $d/r\to\infty$，则 $\epsilon=o(d)$，同时 $|p(s)-F(Z)|+|p(s+\tau)-F(Z)|=O(r)$，矛盾。
相邻两份本身的加强范数由该稿 (4) 是 $O(\epsilon)$。
对稍微移动的时刻可用 $b/2$，并把规范的底项乘固定常数，满足两个原格时间的负三次下限。
所有幅度上盖只变常数。

抽取子列使 $y/r\to z$、$W_Z(s)/\epsilon\to u$。
按 $r$ 除的两份对 $Z$ 的割线向量都为 $z$，按 $\epsilon$ 除的两份格场之间的割线向量为 $u$。
这是因为 $B_X=I$ 且 $\epsilon=o(r)$。
若实际加强范数显著小于分母，相应归一向量为零。
应用[混合公式 (1)](../../../20261211-conformal-locality/choice/drift/normal/mixed.md)，以 $C r,C'\epsilon$ 作统一上盖，实际代回分母时常数按双线性抵消。
左边正是 $W_Z(s+\tau)-W_Z(s)$ 的坐标，右边除 $r\epsilon$ 后趋于 $2\kappa\mathcal C_X(z,u)$。
这证明 (2)。
这里只在无穷远坐标上做二阶差分，第一行的 $o(\epsilon)$ 没有被当成 $o(r\epsilon)$。

## 自动的短窗上盖

令 $t\to\infty$，$\mu(t),Z\to X$，$r=|p(t)-F(Z)|$，要求
$$
             tr\to\infty,\qquad
          \frac{r^8+t^{-3}}{H(t)}\longrightarrow0 .                \tag{3}
$$
则对任意固定 $b>0$，
$$
          \sup_{|w|\le b H(t)^{-1/8}} H(t+w)=O_b(H(t)).              \tag{4}
$$
这个结论使第二差分公式能用于连续多步，不必逐次另选最大时刻。

反设 (4) 不成立。
在半径 $b H(t)^{-1/8}$ 的闭区间取最大值 $M_0$，沿子列有 $H(t)=o(M_0)$。
在当前区间两端各扩充 $4M_j^{-1/8}$。
若新最大值超过 $2M_j$ 就把新区间作为下一轮，否则停止。
必有限步终止，最终**未作最后一次扩充**的区间记为 $I$，最大值记为 $M$。
每个 $s\in I$ 都满足 (1) 的窗口条件，取 $\epsilon=M$、$b=4$，上盖常数二。
总区间长度为 $O_b(H(t)^{-1/8})=o(1/r)$，且为 $o(t)$。
最大值点仍在晚时刻。

在 $I$ 连同两端固定的额外时间内，所有场一致趋于 $X$，坐标偏差均为 $p(t)-F(Z)+o(r)$。
用[速度上盖 (1)、(3)](weight.md)即可。
具体在坐标偏差模长至多 $2r$、场未越出邻域时，任意固定分离读数速度至多 $C_f r^2$，在这段时长上总变化 $o_f(r)$，两种首次越界均被排除。
因此 $M=O(r^2)$，且 $M\gg t^{-3}$，(2) 在 $I$ 内统一给
$$
            |W_Z(s+\tau)-W_Z(s)|\le C r M .
$$
取 $I$ 中一枚 $s_*$ 与 $t$ 相差 $\tau$ 的整数倍，距最大值点至多 $\tau$。
由 $\log H$ 的 Lipschitz 性，$H(s_*)\ge c M$。
故 $|W_Z(s_*)|\ge c'M$，而 $|W_Z(t)|=o(M)$。
沿两者之间的等步长点列相加，左边至多 $o(1/r) C r M=o(M)$，矛盾。

## 可迭代版本

由 (4)，沿一切满足 (3) 的列，(2) 可以取 $\epsilon=H(t)$。
凡沿这样的列，有
$$
 \begin{aligned}
   |W_Z(t)|&\asymp H(t),\\
   p(t+\tau)-p(t)&=W_Z(t)+o(H(t)),\\
   W_Z(t+\sigma\tau)-W_Z(t)
      &=2\sigma\kappa\mathcal C_X(p(t)-F(Z),W_Z(t))
                              +o(r|W_Z(t)|),\qquad \sigma=\pm1 .   \tag{5}
 \end{aligned}
$$
负向式用前一格的正向式，$\log H$ 的 Lipschitz 界保证相邻高度可比，且由[圆锥稿 (1)](cone.md)已知 $H(t)=o(r^2)$。
所以相邻的 $W_Z$ 相差 $O(r|W_Z(t)|)$，相邻坐标只差 $O(H(t))$，代回即可。
上述所有小量对满足同一条件的变化时刻一致，按反例列再抽子列理解。
