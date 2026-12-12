# 两个小盒在首根以前的倒磁荷

ising-max-04（t180），Lacia。候选。用本端[外壁 (3)](../potential/bound.md)（b05a7449）经 09 端[缩点 (1)](../../20261211-ising-c4-09/projection/common.md)（35993015）外推，以及 01 端[两盒合并 (2) 证明](../../20261211-c4-01-dilation-order/rank/join.md)的两盒恒等式。目标是对任意大的两份磁荷保住正负两侧的阈值，误差只乘二点核。供下篇传到[变分值](energy.md)（9dfe7e62）。

取题定实际磁切线及任意正单位。距离为 $L$ 的两中心，非零非负有界紧支体窗 $v_i$ 各支于其半宽 $r$ 盒，$\eta=r/L$ 充分小，$F(v_i)<1$。记
$$
    q_i=J(v_i),\quad R_i=1/q_i,\quad g=g_X(L)=\sqrt{K_X(L)},
    \quad H_a(R)=\frac{R_1R_2-a^2}{R_1+R_2}.
$$
存在只依赖模型的 $C,\gamma>0$。记 $g_\pm=g(1\pm C\eta^\gamma)$，则
$$
 \boxed{\begin{aligned}
    &R_1R_2\ge g_+^2\quad\Longrightarrow\quad
        F(v_1+v_2)\le1\quad\Longrightarrow\quad R_1R_2\ge g_-^2 ,\\
    &F(v_1+v_2)\le1\quad\Longrightarrow\quad
       H_{g_+}(R)\le 1/J(v_1+v_2)\le H_{g_-}(R) .
 \end{aligned}}                                                     \tag{1}
$$
根上取倒数零。合窗可行时两子窗必在首根前，亦可由下列乘积式和共同退步看到。

## 乘积阈值

将两盒各自投到相距固定比例 $L$ 的外壁，得 $1+E_i+\mathrm i O_i$，按单盒 $M(v_i)$ 归一。09 缩点 (1) 写成
$$
    \|O_i-q_i B_i\|_\infty\le C\eta^\gamma g q_i,\qquad
    \|O_i\|_\infty\le Cg q_i,\qquad
    \|E_i\|_\infty\le
                C\eta^\gamma \min(g q_i,g^2 q_i^2).
$$
使用 $g_X(r)\gtrsim g$，$B_i$ 是将中心自旋乘以本行格胞单位再给壁取条件均值。各式是实现格极限上盖，$E_0 B_1B_2\to g^2$。由给壁条件独立，写 $v=v_1+v_2$，
$$
        S=\frac{M(v)}{M(v_1)M(v_2)}
          =1+E_0(E_1E_2-O_1O_2)
          =1-g^2 q_1q_2(1+O(\eta^\gamma)).                        \tag{2}
$$
即使 $v$ 已经越根亦成立。若合窗可行则 $S\ge0$，从而 $g^2 q_1q_2\le1+C'\eta^\gamma$。对只有合窗可行性已知的情形，用 $b v$，$0<b<1$，令 $b\uparrow1$。若任一真子窗有首根，单侧磁荷发散，另一份磁荷下盖为正，矛盾。此处需首根可见，若有界体窗版本未采用该输入，可限光滑窗。反之若 $R_1R_2\ge g_+^2$，因每一侧的磁荷沿共同退步不增，取 $C$ 充分大即得全过程 $S>0$，合窗严格在首根前。

## 合窗的奇分子

远标外推见 01 上述恒等式，单份奇项的远系数正是 $q_i$。故
$$
 \begin{aligned}
          \frac{H(v)}{M(v_1)M(v_2)}
             &=q_1+q_2+(\ell/U)(E_1 O_2+E_2 O_1)\\
             &=(q_1+q_2)[1+O(\eta^\gamma g^2 q_1q_2)] .            \tag{3}
 \end{aligned}
$$
此处 $H(v)=\ell(\sin X(v))$，$U$ 为格胞单位。用共同宿主的远磁泛函范数 $C/g$ 以及两项中偶部的二次上盖。合窗可行时，(2) 已给 $g^2 q_1q_2\le2$，故 (3) 的方括号离零有距。相除得
$$
          \frac1{J(v)}=
          \frac{R_1R_2-g^2+O(\eta^\gamma g^2)}{R_1+R_2}.
$$
只改变 (1) 的 $C$ 即可。全程没有把对配分的加法误差当成首根附近的相对误差。
