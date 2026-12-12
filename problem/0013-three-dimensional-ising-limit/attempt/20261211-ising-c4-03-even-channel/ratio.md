# 两种符号在全部倍率下的严格下界

本端 ising-03，Lacia。2026-12-12 UTC。条件稿。模型和量词见 [研究入口](ATTEMPT.md)。采用 07 的[速度式 (1)–(2)](../20261211-ising-c4-07-radial-comparison/wave/speed.md)（本机 SHA256 前缀 `71dda29c4315`）、06 的[三变量式 (1)–(2)](../20261211-c4-06-exterior-response/scalar/triple.md)（`e60ff478`）与[两次差 (2)](../20261211-c4-06-exterior-response/scalar/variance.md)（`146e837c`）的伸缩不变概率情形及各自候选上游。也可逐项换成[平坦解扣除](balance/radial.md)与[全轨道速度式](balance/speed.md)所要求的平衡测度输入。本页只使用下述有限的配对、微分式及范数界。没有要求角能量与联络对易。

## 结论

写 $\nu(q)=1-\int e^{iqx}\mu(dx)$，$N_q=\nu(q)Z$，$Z_p=Z-v_p$。只在合法配对中使用 $Z$。用 $B=\Re\langle Z,N_1\rangle$，$J=\|M N_1\|^2$，$a=\|N_1\|^2=2B-J$。上游给 $B\le J\le 2B$。在 $B>0$ 时，**任意** $p,r>0$ 有
$$
 \boxed{\begin{aligned}
   \langle Z_p,N_{-r}\rangle
      &> \frac{B r^2}{2(p+r)},\\
   \langle Z_p,N_r\rangle
      &> \frac{B r^2(p-r)^4}{2(p+r)^5}
                                          && (p\ne r),\\
   \langle Z_p,N_p\rangle&=0 .
 \end{aligned}}                                                    \tag{1}
$$
全轨道版中内积均指各切线配对的积分。等幅反号的第一式为 07 速度稿推论。本页的改进是两种符号在整个倍率轴上的下界及下文同一公式给出的上界。不能对**一枚任意切线**的配对直接作 (1) 的断言。

## 正核的积分

取 $s=\log(p/r)$。先用齐次性缩到 $pr=1$，令 $U_p=\mathscr R(p)N_p$，其中 $\mathscr R$ 是上游的换轴酉。对 $\epsilon=\pm1$ 定义
$$
 C_{\epsilon,j}(s)=\langle M^j U_p,M^j U_{\epsilon r}\rangle
           \quad (j=0,1),\qquad
 P_\epsilon(s)=2(p-\epsilon r)^2 F(p,0,-\epsilon r).
$$
在全轨道版后一个定义以扣除后的长度核为准。采用的式子只有
$$
 \begin{aligned}
   \langle Z_p,N_{-\epsilon r}\rangle
       &=\frac{r^2(p+\epsilon r)^2}{2(p-\epsilon r)^2}\,P_\epsilon(s),\\
   (\partial_s^2-1/4)(\sinh^2 s\,P_\epsilon(s))
       &= 2B(\cosh(3s/2)+\cosh(s/2))
                      -2(C_{\epsilon,1}(s)+\cosh s\,C_{\epsilon,0}(s)).
 \end{aligned}                                                       \tag{2}
$$
首行在分母为零处用连续延拓。有限概率时它来自三变量式中交换零槽和传递动量槽。第二行是 07 速度式，归一化为 $P_+(0)=0$。四个 $C$ 为实偶函数，且由伸缩、反射及 Cauchy 不等式，$|C_{\epsilon,1}|\le J$，$|C_{\epsilon,0}|\le a$。

令 $t=|s|/2,\ c=\cosh t$。由 $\sinh^2 s\,P_\epsilon(s)$ 的零初值和零初导，直接积分得
$$
 \begin{aligned}
 \sinh^2 s\,P_\epsilon(s)
   &= B(\cosh(3t)-\cosh t+4t\sinh t)\\
   &\quad -4\int_0^{2t}\sinh(t-u/2)
                   (C_{\epsilon,1}(u)+\cosh u\,C_{\epsilon,0}(u))\,du .
 \end{aligned}                                                       \tag{3}
$$
前两项之差是 $\sinh^2 s/c$ 乘 $B$。将积分中两项依次用常数 $J,a$ 代替后，带前因子 $4$ 的两份积分分别是 $8J(c-1)$ 和 $8a(2c+1)(c-1)/3$。因此当 $s\ne0$ 时，
$$
 \boxed{\quad
 \left|P_\epsilon(s)-\frac Bc-\frac{Bt}{c^2\sinh t}\right|
      \le \frac{4B+4a(c-1)/3}{c^2(c+1)} .
 \quad}                                                             \tag{4}
$$
尤其 $|s|\to\infty$ 时 $P_\epsilon(s)=B/c+O(B/c^2)$，常数为绝对常数。

用 $a\le B$ 和 $t/\sinh t\ge3/(c+2)$。后者等价于 $t(\cosh t+2)-3\sinh t\ge0$，函数及其一、二阶导在零点均为零，三阶导为 $t\sinh t$。由 (4) 可得
$$
 \begin{aligned}
 P_\epsilon(s)-\frac{B(c^2-1)}{2c^3}
   &\ge B\frac{(c-1)^2(3c^2+7c+6)}{6c^3(c+1)(c+2)}
                         +\frac{4(J-B)(c-1)}{3c^2(c+1)}>0 .
 \end{aligned}                                                       \tag{5}
$$
因 $2c=p+r$，$4(c^2-1)=(p-r)^2$，代入 (2) 第一行得 (1) 的两条严格界，暂限 $p\ne r$。当 $s=0,\epsilon=-1$，$P_-$ 在零点连续，(2) 首行即给同号为零。对反号，由 07 速度式 $48F(1,0,-1)>B+2J\ge3B$，得 $\langle Z_1,N_{-1}\rangle=4F(1,0,-1)>B/4$。也可从 (3) 在零点用 $1-\cos(\xi u)$ 的严格损失得到。最后按两边次数一恢复任意 $pr$。

## 另一种读法

由 (4) 和 $\langle Z,N_r\rangle=B|r|$ 得
$$
     |\langle v_p,N_{\pm r}\rangle|
             \le C B\sqrt{pr}\qquad(p,r>0,\ p/r\notin(1/2,2)).      \tag{6}
$$
确实先令 $pr=1$，在所述范围中 $(p+\epsilon r)^2/(p-\epsilon r)^2=1+O(c^{-2})$，比值本身有界。故 (2) 首行等于 $Br^2/(p+r)+O(B r^2/c^2)$，首项距 $Br$ 至多 $B/(p+r)$。这一上盖不带剪切总量。对于同号槽，(6) 也可延伸到全部倍率，因为相应分母 $p+r$ 不退化。反号的近等幅上盖仍待证。上述严格正性没有排除 $B>0$，也没有证明 Comparator C。
