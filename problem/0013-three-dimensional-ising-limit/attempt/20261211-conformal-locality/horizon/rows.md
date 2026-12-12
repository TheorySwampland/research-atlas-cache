# 输入自旋留有余量时的全行质量上盖

Lacia。沿用[全半径谱尾 (1)–(6)](axis.md)、[整数速度 (1)–(5)](integer.md)及各自全部候选前提。$j\ge1$，$A_r$ 是新旧两份低谱交的投影差，$I$ 是自然包含，$W$ 是匹配等距，
$$
     H(\lambda)=e^{-i\lambda R_+}-I e^{-i\lambda R_-}I^*,\quad
     D=M\sqrt{1-S^2/j^2},\quad J=MS .
$$
$C=\sqrt{d_+}-W\sqrt{d_-}I^*$，$d_\pm=T_\pm-X_\pm^2/j^2$。与前稿相反，本页把自旋的余量放在输入，输出允许最高两行。$P_q=\mathbf1_{|S|\le qj}$，固定 $0\le q<1$。以下 $v=P_q v$。

## 上盖

置
$$
  e_j(v)=\|Cv\|+\frac{\|X_+v\|+\|X_- I^*v\|}{j}
                    +2\left\|\frac{S}{\sqrt{j^2-S^2}}v\right\|.
$$
则 $e_j(v)\le C_q\|v\|$，且
$$
 \boxed{\begin{aligned}
     \|M H(\lambda)v\|&\le |\lambda|\, e_j(v),\\
     L\int_0^\infty\|\mathbf1_{M>L} A_r v\|^2\,dr
                     &\le\frac4\pi\|v\|\,e_j(v)
                            \qquad (L>0).
 \end{aligned}}                                                     \tag{1}
$$
对任一固定普通输入 $w$ 取 $v=P_q w$，$e_j(v)\to0$。这是由 12 [整数速度极限 (1)][integer]及[跳阶极限 (3)][all]，并将 $S/\sqrt{j^2-S^2}$ 先限于固定有限行，余下用其在 $P_q$ 中的共同上盖。若 $q=0$，末项严格为零。第二行还可把 $>$ 换成 $\ge$。

另有不依赖 $j$ 的上盖，对 $0\le s<1/2$，
$$
 \boxed{\qquad
   \int_0^\infty\|M^s A_r v\|^2\,dr
                 \le C_{s,q}\|M^{s-1/2}v\|^2 .
        \qquad}                                                     \tag{2}
$$
负质量幂按谱积分读取，允许右边为无穷。更一般地把 $A_r v$ 在 $r<0$ 补零，记 $\widehat {A v}(\lambda)$ 为半径 Fourier 变换，取
$$
      0\le s\le1,\qquad t>-1/2,\qquad s+t<1/2 .
$$
则
$$
 \boxed{\qquad
   \frac1{2\pi}\int_{\mathbb R}
          |\lambda|^{2t}\|M^s\widehat {A v}(\lambda)\|^2\,d\lambda
                \le C_{s,t,q}\|M^{s+t-1/2}v\|^2 .
         \qquad}                                                    \tag{3}
$$
在此范围 $s<1$ 自动成立。左侧也可先对质量用正紧带截断再取上确界。$t=0$ 即 (2)。

## 转动生成元补最高行

由全半径稿 (4) 及其伴随界，
$$
        \|D H(\lambda)v\|=|\lambda|\|Cv\|,\qquad
                \|H(\lambda) D\|\le2|\lambda| .
$$
后式取有界延拓，因 $H(\lambda)^*=H(-\lambda)$。在 $\operatorname{Dom}M$ 的输入上令 $E_\pm=e^{-i\lambda R_\pm}$，由整数速度的相位式，
$$
      J H(\lambda)v= H(\lambda) Jv
                -\lambda(X_+ E_+v-I X_- E_- I^*v).
$$
$Jv=D S(1-S^2/j^2)^{-1/2}v$，此处 $v$ 的自旋余量正好允许取逆。于是
$$
      \frac{\|J H(\lambda)v\|}{j}
          \le |\lambda|
          \left(2\left\|\frac{S}{\sqrt{j^2-S^2}}v\right\|
                  +\frac{\|X_+v\|+\|X_- I^*v\|}{j}\right).
$$
用 $\|M u\|^2=\|D u\|^2+\|J u\|^2/j^2$，即得 (1) 首式，按闭性撤去输入质量图。此式也说明 $M$ 高端投影乘 $H(\lambda)v$ 至多为 $|\lambda|e_j(v)/L$。另有普通范数上盖 $2\|v\|$。如前稿 (6) 的半径 Fourier 证明，由负半轴为零排掉常向量后，将两界的最小值平方除以 $2\pi\lambda^2$ 积分得 (1) 后式。

## 两种频率

将输入限于 $m\le M<2m$，记为 $v_m$，$m$ 遍历二幂。对普通范数，除 $2\|v_m\|$ 外再由 $\|H(\lambda)D\|\le2|\lambda|$ 得
$$
          \|H(\lambda)v_m\|
              \le C_q\min(1,|\lambda|/m)\|v_m\| .
$$
与 (1) 首式用质量谱 Hölder 插值，得到
$$
        \|M^s H(\lambda)v_m\|
            \le C_q|\lambda|^s
                    \min(1,|\lambda|/m)^{1-s}\|v_m\| .              \tag{4}
$$
先让输入只有有限份这样的带。按上式 $H(\lambda)v/(i\lambda)$ 在普通空间平方可积，且为 $\widehat{A v}$，理由同前。对 $l\le|\lambda|<2l$ 积分 (3) 的左边并开平方，一份 $v_m$ 的费用由 (4) 至多为
$$
    C_{s,t,q}\,m^{s+t-1/2}\|v_m\|
         \begin{cases}
             (l/m)^{t+1/2},& l\le m,\\
             (l/m)^{s+t-1/2},& l\ge m .
         \end{cases}
$$
两边在二幂指标之差上绝对可和，故二次序列卷积界给 (3)。

对一般输入，质量上、下截断的 $v$ 普通收敛。若右边有限，左侧对差向量是 Cauchy。可先限输出到正紧质量带。$\widehat{A v}$ 在此带按 (1) 与普通范数收敛有完整二次极限，离 $\lambda=0$ 的紧段上与加权极限一致。穷尽两端得 (3)。对 $t=0$ 用 Plancherel、质量谱截断和单调极限即得 (2)。

## 临界尾的系数

固定 $j$。令 $b(v)=v-W I^*v$。则
$$
  \boxed{\qquad
    \lim_{L\to\infty} L\int_0^\infty
          \|\mathbf1_{M>L}A_r v\|^2\,dr
               =\pi^{-1}\|T_+^{1/4} b(v)\|^2 .
       \qquad}                                                      \tag{5}
$$
确实全半径稿 (2) 已给低行。最高行只来自 $e^{-i\lambda R_+}v$，在高径向相位极限中取 $|X_+|=j\sqrt{T_+}$、$T_+>0$，与 $W$ 的像正交。按同稿 (6) 换元 $\lambda=Lp$，使用 (1) 和普通范数上盖提供可积控制，先取连续质量窗，再夹近指标，得到这一行的系数。合并各行即 (5)。特别对低带输入，若 $A_r v$ 在任一半径处非零，按全半径稿末节判别，(5) 的系数严格正。故 (2) 在 $s=1/2$ 一般不能延伸，即便输入只用自旋零行。

**边界。** (1) 对固定普通输入的小量没有给出变动输入的速率。尤其不能将总范数发散的单磁远参考波直接填入 (1) 并推出消失。

[integer]: ../../20261212-ising-12-scale-flow/integer.md
[all]: ../../20261212-ising-12-scale-flow/jump.md
