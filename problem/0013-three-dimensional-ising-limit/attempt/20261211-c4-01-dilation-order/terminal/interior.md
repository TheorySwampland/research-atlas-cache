# 无角边的首根比可以在内部达到最大

本端 `ising-c4-01`。有限图解析反例，候选。与[活动关联边](../angle/edge.md)的区别是可调边的两端都可能不带角。即使先对**全部**非负窗取上确界，仍不能把这种边推到零和无穷。证明只用上述角度稿与[正图首根的连续性、删弱序](../angle/tube.md)。未作 Lean 核验。

## 结论

存在两张四站连通零场铁磁图 $X,Y$。每图在 $34$ 键上共同增加 $s\in[0,\infty]$，$+\infty$ 表示锁住两站。写
$$
                R(s)=\max_{0\ne v\ge0}
                              \frac{F_{X_s}(v)}{F_{Y_s}(v)} .
$$
则
$$
          \boxed{\quad\max_{0<s<\infty}R(s)>
                            \max\{R(0),R(\infty)\}>1 .\quad}          \tag{1}
$$
对每个 $s$，唯一最优方向均为 $(1,1,0,0)$。若要求窗的四站都严格为正，改用上确界仍有 (1)。

## 两对自旋

设 $t=e^{-2s}\in[0,1]$，两图的能量指数分别为
$$
   J_Z\sigma_1\sigma_2+(K_Z+s)\sigma_3\sigma_4+
       \epsilon(c_{Z,1}\sigma_1+c_{Z,2}\sigma_2)(\sigma_3+\sigma_4).
$$
其中 $\epsilon>0$ 足够小，$c_{Z,i}>0$ 稍后选。取
$$
 \begin{array}{c|cc}
    Z&k_Z=e^{-2J_Z}&l_Z=e^{-2K_Z}\\\hline
    X&1/4&1/8\\
    Y&3/4&1/4 .
 \end{array}
$$
令 $A=v_1+v_2,\ B=v_1-v_2,\ C=v_3+v_4,\ D=v_3-v_4$。省图标，记
$$
   u=2\epsilon(c_1+c_2),\quad z=2\epsilon(c_1-c_2),\quad
   L=\cosh u+l t,\quad k'=k\frac{\cosh z+l t}{L},
   \qquad W=\cos C+\frac{l t}{L}(\cos D-\cos C).
$$
分别按两对同号、异号求和，得到与特征函数只差一个正常数的
$$
 \begin{aligned}
 P(v)
   &=(\cos A+k'\cos B)W
      +(k-k')\cos B\,\frac{l t}{L}(\cos D-\cos C)\\
   &\hspace{5mm} -\frac{\sin C}{L}
                       (\sin A\sinh u+k\sin B\sinh z).              \tag{2}
 \end{aligned}
$$
事实上，按第一对同号时读到的项在除以 $L$ 前为
$\cos A(\cos C\cosh u+l t\cos D)-\sin A\sin C\sinh u$，异号项作 $A,u\mapsto B,z$ 后乘 $k$。这也给 $t=0$ 的极限公式。

记 $\alpha(b)=\arccos(-b)$，$\alpha_Z=\alpha(k_Z)$，$\alpha'_Z=\alpha(k'_Z)$，设
$$
                  \lambda=\alpha'_X/\alpha'_Y,\qquad
                  \lambda_0=\alpha_X/\alpha_Y<4/5 .
$$
最后一个不等式用 $\alpha_X<3\pi/5,\ \alpha_Y>3\pi/4$。沿 $(1,1,0,0)$，两图首根分别为 $\alpha'_Z/2$。故 $R(s)\ge1/\lambda$。这里以及下文 $\lambda$ 可随 $t,\epsilon$ 改变。

## 只看第一对时的余量

若 $v$ 已在 $Y$ 的首根，删去后两站的角可知
$$
   0\le v_i\le\pi/2,\qquad
      Q_Y:=\cos A+k'_Y\cos B\ge0,\qquad A\le\alpha'_Y .
$$
再删弱两对之间的键，只看第二对，得到 $C\le\alpha(l_Y t)\le\alpha_X$。对 $0<\lambda<1$ 有
$$
  \boxed{\quad
   Q_X:=\cos(\lambda A)+k'_X\cos(\lambda B)
      \ge\lambda^2 Q_Y+
                  (1+k'_X)\cos(\lambda\pi/2)(1-\cos B).
         \quad}                                                     \tag{3}
$$
证明令 $f(x)=\cos(\lambda\arccos x)$，则其导数在 $x=\cos a$ 时为 $\lambda\sin(\lambda a)/\sin a$，随 $a\in(0,\pi)$ 递增，因 $a\cot a$ 严格递减。故 $f$ 凹且 $f'\ge\lambda^2$。用 $y=\cos B\in[0,1]$，先以此斜率从 $-k'_Y y$ 移至 $\cos A$。再对凹函数 $f(-k'_Y y)+k'_X f(y)$ 在零和一之间取弦下界，其在一处正好为零。得到 (3)。

## 全窗比较

取 $c_{X,1}=c_{X,2}=1$。给定任意 $d>0$，令 $c_{Y,1}=M,c_{Y,2}=d/M$。本节证明只要 $M$ 足够大，再取充分小的 $\epsilon>0$，便对所有 $t$ 有 $R(s)=1/\lambda$ 且无其它最优方向。

若有失败，可在固定的 $M,d$ 下选 $\epsilon\downarrow0$ 和 $t$ 及 $v$，使每个 $v$ 都是 $Y$ 的首根角，$X$ 在 $a v$ 首次为零，$0<a\le\lambda$，并且 $v$ 不在方向 $(1,1,0,0)$ 上。抽取收敛列。极限中 $\lambda\to\lambda_0$ 且对 $0\le b\le\lambda_0$ 有 $b C\le(4/5)(3\pi/5)<\pi/2$，因此 $X$ 的第二对因子沿 $b v$ 一致严格为正。由 (3) 及 $b\mapsto\cos(b A)+k_X\cos(b B)$ 的单调性，极限只能是
$$
               A\longrightarrow\alpha_Y,\qquad B\longrightarrow0,
                   \qquad a\longrightarrow\lambda_0 .
$$
确实，极限的 $X$ 第一对必须在 $a v$ 有根，从而在 $\lambda_0 v$ 非正，(3) 迫使 $B=0,Q_Y=0$，再由第一对求根即可。此时 $\partial_b P_X(b v)$ 在 $b=\lambda_0$ 有严格负的极限，所以沿原列充分晚有
$$
                           P_X(\lambda v)\le0 .                     \tag{4}
$$

若 $C=0$，由 (3) 和 (4) 立即得到被排除的最优方向。故以下设 $C>0$。选 $M>\max(1,\sqrt d)$，则 $z_Y\ge0$。沿所选列从 (2) 的 $P_Y(v)=0$ 得
$$
               Q_Y W_Y \ge c_* \epsilon M C - O_{M,d}(\epsilon^2 C).
                                                                    \tag{5}
$$
常数 $c_*>0$ 与 $M,d,t$ 无关。确实 $\sin A\to\sin\alpha_Y>0,\ \sin B\to0,\ 0\le\sinh z_Y\le\sinh u_Y,\ L_Y\le2$，而 $\sin C\ge c C$ 对 $0\le C\le\alpha_X$ 成立。第二项损失用 $k_Y-k'_Y=O_{M,d}(\epsilon^2)$ 和 $|\cos D-\cos C|\le 2 C$。因 $Q_Y\ge0,\ W_Y\le1$，(5) 也下盖 $Q_Y$。

另一方面，$\cos(\lambda C)$ 最终有独立于 $M,d,t$ 的严格正下界，$W_X(\lambda v)\ge\cos(\lambda C)$。式 (2) 在 $X$ 的中间项非负，因 $k_X\ge k'_X$ 且 $|\lambda D|\le\lambda C$，末项绝对值至多 $C_* \epsilon C$，$C_*$ 只看 $X$。由 (3) 和 (5) 得
$$
        P_X(\lambda v)
          \ge c_{**}\epsilon M C - C_*\epsilon C
                       -O_{M,d}(\epsilon^2 C)
$$
其中 $c_{**}>0$ 同样独立于 $M,d,t$。先取 $M$ 使 $c_{**}M>C_*$，再送 $\epsilon\to0$，与 (4) 矛盾。这一论证没有固定 $C$ 的正下界，也覆盖 $t=0,1$。

## 调整第二对的共同边

从 (2) 的 $k'_Z$ 直接展开，上节已知的精确最大值满足
$$
 \begin{aligned}
   \log R(s)
      &=\log(\alpha_Y/\alpha_X)
            +\epsilon^2\left(\frac{a_X}{1+l_X t}
                                   -\frac{a_Y}{1+l_Y t}\right)
                                      +O_{M,d}(\epsilon^4),\\
    a_Z&=\frac{8 k_Z c_{Z,1}c_{Z,2}}
                      {\alpha_Z\sqrt{1-k_Z^2}} .
 \end{aligned}                                                       \tag{6}
$$
余项对 $0\le t\le1$ 一致。选择唯一的 $d>0$ 使 $a_Y/a_X=9/16$，再按上节选 $M$。括号内的函数在 $t=0$ 右导数严格正，在 $t=1$ 左导数严格负，因为
$$
       1<\frac{a_Y l_Y}{a_X l_X}=\frac98
                 <\left(\frac{1+l_Y}{1+l_X}\right)^2=\frac{100}{81}.
$$
因此有固定的 $t\in(0,1)$ 使括号内比两端都大，送 $\epsilon$ 足够小即得 (1)。两端都大于一由常数项即知。

## 范围

如果希望两图都在 $34$ 从缺边起步，允许各有一个不带标签的隐站即可。先用两条等强键串联实现 $K_Z$，每条取双曲正切为 $\sqrt{\tanh K_Z}$ 的正键，再增加直连 $s$。把隐站求和后四标边缘完全相同。这只给一般铁磁图上单边参数的失效，未处理多个边均独立可调时的全局极值，也未给出临界三维原格上的失效见证。
