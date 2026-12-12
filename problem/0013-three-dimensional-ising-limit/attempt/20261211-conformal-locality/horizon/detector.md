# 两侧同真空向量之差的直线探测器

仍用[真面单块更新 (1)–(4)](score.md)的候选输入，并用[双面条件核 (1)–(3)][kernel]和[真实楔的模数据][wedge]。记 $E_H=\mathbf1_{D\le H}$，$D$ 是物理能量。$L$ 以下表算子，$L(x)$ 为沿零时平面单位方向 $e$ 平移 $x$ 后的算子。

## 一般估计

设 $L=\sum_{j\ge0}A_j$，$A_j$ 与半宽 $r_j\ge1$ 的零时方片 $B_j$ 外全部有界磁乘法对易。假设
$$
           L\Omega=0,\qquad
           \sum_j e^{K r_j^{2/3}}\|A_j\|<\infty
                         \quad\text{对每个固定 }K>0.
$$
则对任意固定有限 $H,H'>0$，
$$
 \boxed{\quad
       \int_{\mathbb R}\|E_{H'}L(x)E_H w\|^2 dx
                                 \le C_{H,H',L}\|w\|^2 .\quad}       \tag{1}
$$
若 $w=E_H w$ 的 $e$ 方向动量落在长度 $\delta$ 的任意一段，就有
$$
        \|E_{H'}Lw\|\le C'_{H,H',L}\sqrt\delta\,\|w\| .                \tag{2}
$$
常数只用上述和中一个固定 $K$ 的上盖。外片中心可以逐项不同。两式的**输出能带**不可在此证明中去掉。

### 局域真空向量与低能量向量的逐点乘积

先取一项 $A$，方片 $B$ 半宽 $r$，$U$ 表零时记录，$V$ 是片外记录，$G_t$ 是高度 $t>0$ 的整面。在 $\mathcal H=L^2(\pi)$ 写 $a(U)=(A\Omega)(U)$。对任意只读 $V$ 的有界函数 $b$，由对易性
$$
              \|b a\|_2=\|A b\|_2\le\|A\|\|b\|_2 .
$$
故 $\mathbb E[|a|^2\mid V]\le\|A\|^2$。给定 $V$ 后，片内全部记录与 $G_t$ 的条件联合律对条件边际积的密度至多 $\exp(C(1+r/t)^2)$。具体可把 $B$ 切成 $O((1+r/t)^2)$ 个边长不超过 $t$ 的小片，逐片按[共同实场赔率 (3)][odds]比较，已列入的片并入共同条件。[双面核 (3)][kernel]及[多片条件比较 (4)][ground]的论证允许给定零时整片外部，亦可先对有限记录传递再穷尽。于是
$$
       \mathbb E[|a|^2\mid G_t,V]
                              \le e^{C(1+r/t)^2}\|A\|^2 .
$$
这里 $a$ 本身不必只读局部记录。若 $\eta=E_{H'}\eta$，以 $b=e^{tD}\eta$ 写 $\eta(U)=\mathbb E[b(G_t)\mid U]$。条件 Cauchy–Schwarz 和上式给
$$
 \begin{aligned}
       \|\eta a\|_2^2
         &\le\mathbb E[|b(G_t)|^2|a(U)|^2]\\
         &\le e^{2tH'+C(1+r/t)^2}\|A\|^2\|\eta\|^2 .
 \end{aligned}
$$
取 $t=r^{2/3}$，得到
$$
                    \|\eta a\|_2\le e^{C_{H'}r^{2/3}}
                                         \|A\|\|\eta\| .            \tag{3}
$$
增大虚时高度是为了使两面条件密度和低能带上的逆热代价都小于一次指数。

### 减去乘法

对任意 $w$，令 $P_B$ 为给定 $V$ 的条件期望，$Q_B=1-P_B$。由上面的片外估计先截断再恢复得 $A P_B w=a\,P_B w$。取 $\eta=E_{H'}\eta$，用 (3) 定义乘法的配对，则
$$
     \langle\eta,Aw\rangle-\mathbb E[\bar\eta a w]
       =\langle\eta,A Q_Bw\rangle-\mathbb E[\bar\eta a Q_Bw] .
$$
右边绝对值至多 $(1+e^{C_{H'}r^{2/3}})\|A\|\|\eta\|\|Q_Bw\|$。对 $A_j$ 求和，左边所有乘法项之和为零。确实 $\sum_j a_j=L\Omega=0$ 于 $L^2$，且 $\sum_j\bar\eta a_j$ 由 (3) 在 $L^2$ 绝对收敛，故其和亦为零。对每一平移及任意 $w=E_Hw$ 得
$$
           \|E_{H'}L(x)w\|
            \le\sum_j (1+e^{C_{H'}r_j^{2/3}})
                       \|A_j\|\|Q_{B_j+xe}w\| .                    \tag{4}
$$
用[直线平方和](score.md#窄动量)逐项取 $x$ 的二次范数，多付 $C\sqrt{r_j}(1+r_jH)^{m/2}$，证 (1)。直接用[窄动量 (2)](score.md)于 (4) 给 (2)。

## 跨模条带的两侧代表

取 $M=\mathcal M(W)$，$W=\{u<0,\ v>0\}$，$\Delta,J$ 是其模算子及模共轭。记 $B=-\log\Delta/(2\pi)$，$A_s=e^{isB}A e^{-isB}$。设 $A$ 为紧含于 $W$ 的一枚固定菱形中的有界算子。取 $2/3<\lambda<1$，
$$
   h(z)=\exp[-\cosh(\lambda(z-i\pi/2))],\qquad k(s)=h(s+i\pi) .
$$
置
$$
          C=\int_{\mathbb R}h(s)A_s\,ds\in M,\qquad
          C'=\int_{\mathbb R} k(s)J A_s^*J\,ds\in M' .               \tag{5}
$$
积分按弱算子积分。两侧真空向量相等，且 $L=C'-C$ 满足 (1)–(2)。

证明。$J A_s^*J\Omega=e^{-\pi B}A_s\Omega$。用 $\widehat h(b)=\int h(s)e^{isb}ds$，由条带内一致的
$$
      |h(s+it)|\le\exp[-\cos(\lambda\pi/2)\cosh(\lambda s)],
                   \qquad 0\le t\le\pi ,
$$
得 $\widehat k(b)=e^{\pi b}\widehat h(b)$。先限 $B$ 在任一紧谱段上即得 $C'\Omega=C\Omega$，解除截断仍成立。由[楔模推进及反射][wedge]，$j\le|s|<j+1$ 的两项均在以半径 $C_A e^j$ 的零时盘为底的菱形内，故同更大方片外的有界面乘法对易。其积分的范数至多 $C\|A\|\exp(-c e^{\lambda j})$，恰可用 (1) 的求和条件。全部估计对同一紧菱形中的有界算子单位球一致。若需 $\int h=1$，可用中线的实正积分作共同归一化。

特别对 $F\in M$，
$$
          [F,C]\Omega=(C'-C)F\Omega .                              \tag{6}
$$
若 $F$ 无界闭且从属于 $M$，$\Omega\in\operatorname{Dom}F$，则 $C\Omega=C'\Omega$ 亦在其域内，(6) 仍成立。因此只要按能量和横动量分片后 (2) 的右边可和，就能对这类磁输入用 (6)。若 $F\Omega$ 只是在范数中接近一枚窄频波，为得到 $O(\sqrt\delta)$，必须同样控制余项。

## 接续到角频时的未完点

目标是[移相消去 (1)–(2)](carrier.md)所测的反向零旋转频率。02 的[磁预解式 (1)][magnetic]与[角尾 (1)、(6)][angular]给出磁腿虚度 $\delta^2 z$ 时可用的静止自旋相位及大自旋上盖。一个拟用 (6) 的步骤，是把逼近零轴的磁腿分到两楔，控制它与固定应力窗的因果交换子，再在输出静止系中保持磁腿的方向固定，沿该腿的纵向动量作解析估计。若能统一控制去掉静止自旋相位后的参数变化，才可与[移相消去](carrier.md)比较。仅有静止自旋尾不能控制横位置导数。

当前 (5) 的 $A$ **要求有界**。[实时间应力 (1)–(2)][stress]给能量图上盖和局域从属，尚未直接给出 (3) 所需的估计。具体地，若要在 (4) 用无界的局域窗，第一项只需 $\|A^* E_{H'}\|$，第二项仍需
$$
             \sup_{\eta=E_{H'}\eta,\ \|\eta\|\le1}
                          \|\eta (A\Omega)\|_2 .
$$
若在半宽 $r$ 内已知 $\|\mathbb E[|A\Omega|^2\mid V]\|_\infty^{1/2}$ 仅按 $r$ 的固定幂增长，上述 (3) 仍能处理第二项，第一项可在伴随配对中先对片外有界乘法用从属关系再作二次逼近。仅将 $A$ 作有界截断会让 (3) 的常数依赖截断，不能直接解除。另须核实带有条带卷积的应力测试足以恢复原张量、磁腿分楔及其能带尾、因果分裂的低虚度归一化和移相后的导数界。这些步骤均未由本页建立。

[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[magnetic]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
