# 任意带噪位置报告的磁预解误差有幂次分界

ising-max-10，Lacia。采用[低阶泛函 (1)](regular.md)、[位置报告 (1)–(4)](channel.md)和 02 [逆权容量 (1)、(3)](../../20261211-ising-c4-02-entropy/glancing/capacity.md)（86b2aa13）的候选输入。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际磁切线族中任意非空双向紧不变集。取该集上一份 02 所用的二点逆权 $\tau$，指数 $d_0=1/2+\delta,\ 0<\delta<1/4$。不要求各切线上的二点纯幂或整未来锥标准。

## 读什么

仍用奇内部空间。直积分中的目标及基准为
$$
      W_X=\frac{(H_X+1)^{-1}\Phi_X}{N_X(1)},\qquad Z_X,\qquad
      Q=\Lambda^2,\quad B=\int\|\mathbf1_{\Lambda\le1} Z_X\|^2d\tau(X).
$$
$Z$ 仅是局部普通向量，乘 $e^{-Q/2}$ 后为普通向量。$W$ 在质量一阶图。给定[精度上界 $n$](channel.md#报告) 的任意核与有界实解码 $d$，取
$$
 \begin{aligned}
     \mathcal E(K,d)
       &=\|e^{-Q/2}(W-A(\mu)Z)\|^2
                     +\|e^{-Q/2}\sqrt{V(\mu)}Z\|^2,\\
     A(p)&=K_p d,\qquad V(p)=K_p (d-A(p))^2,\qquad
      E_n=\inf_{K,d}\mathcal E(K,d).
 \end{aligned}                                                       \tag{1}
$$
这是对报告随机性取完平方均值的误差。只用位置谱上两波的二乘二 Gram 测度。没有把 $W$ 先验写成 $Z$ 的倍数。特别在 $Z$ 消失的地方，第一项完整保留 $W$ 的能量。核允许按 $n$ 调整，可使用整份位置概率。各切线用同一核，输出没有额外的 $X$ 读数。

## 二择一

令 $\gamma>0$ 为低阶泛函稿 (1) 的任一许可值，$n\ge1$。则有以下分界。

* 若 $\operatorname{supp}\tau$ 上每条切线都以 $d_0$ 整场伸缩协变，则
$$
 \boxed{\qquad
     \lim_{n\to\infty} n E_n
             =\int_0^\infty e^{-r^2} |k'(r)|^2\,d(B r^{2\delta})
                      \in(0,\infty),\quad
     k(r)=\frac1{\Gamma(1-\delta)}
          \int_0^\infty e^{-u-r^2/(4u)}u^{-\delta} du .
       \qquad}                                                      \tag{2}
$$
* 否则，存在常数 $c_\tau>0$，使
$$
 \boxed{\qquad
           E_n\ge c_\tau n^{-1+\gamma}\qquad(n\ge1).
         \qquad}                                                     \tag{3}
$$
$ c_\tau $ 也可依赖 $\gamma$。即使位置全部信息最终能在普通范数中恢复该波，(3) 仍会排除通常的 $1/n$ 平方误差速率。没有要求取得最优报告。

## 先证明非固定时的下界

由 02 逆权容量 (3) 在 $z=1$ 的严格分支，存在 $a>0$ 使
$$
        \mathcal L(e^{-a Q}W)>0,\qquad
        \mathcal L=\int (B_X+4\delta c_X)d\tau .
$$
这是同一磁预解波，$B_X$ 为 $H_X Q_X Z_X$ 的局部型，与标量 $B$ 不同。该读数按紧长度截断极限定义，故可固定一枚紧支光滑径向窗 $b$ 使 $\mathcal L(b W)>0$。可取其在零端附近为常数。原窗在零端为 $e^{-a r^2}$，将其在 $r<h$ 改为一，差一致为 $O(h^2)$，一阶导数差 $O(h)$，在 $W$ 的质量图中趋零。这里使用径向乘子的一阶图界。此后半径 $R$ 和窗 $b$ 均不随报告改变。

写 $e=\sqrt{\mathcal E(K,d)}$。由 (1) 及位置报告 (3)–(4)，
$$
   v=b(\Lambda)(W-A(\mu) Z),\qquad
   \mathcal L(v)=\mathcal L(b W),\qquad
   \|v\|\le C_R e,\quad
   \|Dv\|\le C_{R,b}(1+\sqrt n\,e) .
$$
确实 $b'$ 项用 $A Z=W-(W-A Z)$，而 $e^{-Q/2}$ 在带内有严格下界。取低阶泛函 (1)，得
$$
     0<\mathcal L(b W)\le C e^\gamma (1+\sqrt n\,e)^{1-\gamma}
                      \le C'(e^\gamma + n^{(1-\gamma)/2}e).
$$
故对全部报告都有 (3)。

## 固定支撑上的常数

02 逆权容量稿的参考磁热波表示给 $W=k(\Lambda) Z$。按该稿，$k$ 在零端为一，$k'=O(r^{1-2\delta})$，在无穷端指数下降。取 $l(p)+n^{-1/2}\mathcal N(0,1)$ 的单数报告，用 $k$ 的偶延拓解码。对每个 $r>0$ 的平方差乘 $n$ 后趋 $|k'(r)|^2$，可由共同 Lipschitz 上盖和噪声二阶矩支配。得 (2) 的上极限。

反向取任意一列 $n\mathcal E(K,d)$ 有界的报告。对每个单位形状 $\nu$，沿 $p=r_*\nu$ 的 $W_2$ 距离恰为半径之差。由位置报告 (2)，
$$
      |\partial_r A(r_*\nu)|^2\le n V(r_*\nu)
                           \qquad(dr\text{ 几乎处处}).
$$
在 $e^{-r^2}d(B r^{2\delta})d\mathbb P(\nu)$ 中，$A(r_*\nu)$ 由 (1) 强趋 $k(r)$，导数平方积分至多 $n\mathcal E(K,d)$，其中 $\mathbb P$ 为 02 [位置乘积式 (2)](../../20261211-ising-c4-02-entropy/glancing/visible.md)。逐个内紧径向段用弱导数的闭性及下半连续性，再穷尽，得到下极限。取逼近下确界的报告即证 (2)。

## 范围

(3) 的常数没有跨逆权统一的声明。该分界判别一份逆权的支撑，未证明实际模型有相应的预测上盖，亦未证明逆权支撑覆盖全切线。即便一份支撑固定，仍不能从这里选出全格距的唯一场律。
