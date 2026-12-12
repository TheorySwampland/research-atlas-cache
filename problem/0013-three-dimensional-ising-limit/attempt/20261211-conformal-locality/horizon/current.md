# 磁系数的零自旋输出与多层角矩阵

Lacia。采用[相邻层匹配](match.md)、[等距的一阶式](transport.md)、[整数速度](integer.md)、12 [径向能量 (1)][resistance]及其候选前提。固定一条实际磁切线；公式可逐纤维作共同直积分。每层限于正质量奇内部空间的 $H_j=\{|S|\le j\}$。自然包含常略去，$\Pi_0=\mathbf1_{S=0}$，$S^\dagger$ 为非零整数行上的 $1/S$，零行补零。记
$$
         N_j=X_j/\sqrt{T_j}\quad(T_j>0),\qquad N_j=0\quad(T_j=0).
$$
这是与 $R_j,T_j$ 对易的有号整数速度。$W_j$ 是 $j-1$ 到 $j$ 的匹配等距，$W_{jk}=W_j\cdots W_{k+1}$，$0\le k<j$。对 $k=j$ 记 $W_{jj}=\mathbf1_{T_j>0}$。

## 每层的一份等距

对光滑紧窗 $\phi$ 置 $f(s)=\int_s^\infty\phi(r)\,dr$，取 $R$ 大于窗的上端。定义
$$
    h_j(\phi)=\sqrt{T_j}\phi(R_j)z_{R,j},\qquad
    \Gamma_j h_j(\phi)=M f(R_j) z_{R,j}.
$$
只读非负轴。$h_j$ 及右端向量在 $R$ 增大时不变。记 $\mathcal A_j$ 为这些 $h_j(\phi)$ 的闭张成，$Z_j=\Pi_0\Gamma_j$。则 $\Gamma_j:\mathcal A_j\to H_j$ 是等距，$\mathcal A_j$ 约化 $R_j$，且对任意 $h\in\mathcal A_j$，
$$
 \boxed{\begin{aligned}
          S\Gamma_j h&=i N_j h,\qquad \Pi_0 N_j h=0,\\
          \Gamma_j h&=Z_j h+i S^\dagger N_j h,\\
          \|Z_j h\|^2&=\|h\|^2-\|S^\dagger N_j h\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
不假设 $N_j$ 保持 $\mathcal A_j$。特别零层 $Z_0$ 是等距；第一层 $\|Z_1 h\|=\|\mathbf1_{N_1=0}h\|$。

证明。整数速度稿 (3) 给 $J f(R_j)z_{R,j}=i N_j h_j(\phi)$，$J=MS$。在 $j\ge1$，12 径向能量稿 (1) 给
$$
    \|\sqrt{1-S^2/j^2}\, M f(R_j)z_{R,j}\|^2
              =\|h_j(\phi)\|^2-j^{-2}\|N_j h_j(\phi)\|^2.
$$
加回 $j^{-2}\|J f(R_j)z_{R,j}\|^2$ 即得等距，复窗也适用。零层直接用该稿不扣速度的版本。因窗能再乘有界光滑紧窗，闭空间约化 $R_j$。延拓得 (1)。$j=1$ 的特式用 $\Pi_0 N_1 h=0$，此时 $S^\dagger$ 在非零两行保模。

## 两个高相位端

在 $\mathcal A_j$ 上有
$$
 \boxed{\begin{aligned}
   e^{i\lambda R_j}\Gamma_j e^{-i\lambda R_j}
                &\longrightarrow -i\operatorname{sgn}(\lambda)\,1,\\
   e^{i\lambda R_0} Z_j e^{-i\lambda R_j}
                &\longrightarrow -i\operatorname{sgn}(\lambda)\,W_{j0}^*
                                            \qquad(\lambda\to\pm\infty).
 \end{aligned}}                                                     \tag{2}
$$
均为逐向量的强极限，首行右端指自然包含。这里的 $W_{j0}^*$ 会把非零速度行消去。

先取 $\phi$ 支在正半轴内紧段，$v=\phi(R_j)z_{R,j}$ 在质量图中。$e^{-i\lambda R_j}h_j(\phi)$ 所用窗的原函数与 $e^{-i\lambda s}\phi(s)/(i\lambda)$ 的导数相差 $O(1/|\lambda|)$，两者在大端都为零。故按等距式，
$$
     \Gamma_j e^{-i\lambda R_j}h_j(\phi)
                =(i\lambda)^{-1}M e^{-i\lambda R_j}v+o(1).
$$
由整数稿的联合主项及相位范数，
$|\lambda|^{-1}e^{i\lambda R_j} M e^{-i\lambda R_j}v\to\sqrt{T_j}v$ 强，证首行。$\mathcal A_j$ 中 $R_j=0$ 无质量，因为 $R_j\le0$ 的空间包含于真实零长度核。可在 $\mathcal A_j$ 用正轴内紧窗稠密逼近。

对 $j\ge1$，在正速度空间使用
$$
   e^{i\lambda R_{j-1}} I_j^* e^{-i\lambda R_j}
                               \longrightarrow W_j^*
                       \quad\text{于 }\{T_j>0\}.
$$
在 $|N_j|<j$ 部分这是[匹配 (2)](match.md)。在 $|N_j|=j$ 部分，按整数稿的联合主项，原列去最高两行的投影经相位共轭后强趋零。确实先把 $T_j$ 下截在正数上方，此时可在有限条联合谱曲线的离零段用连续函数区别最高两行与其余各行，再撤截断。按有限次收缩的乘积和 $W_j^*$ 的速度交织得 $e^{i\lambda R_0}\Pi_0 e^{-i\lambda R_j}\to W_{j0}^*$ 于正速度部分。结合首行得 (2) 次式。

## 相邻层的矩阵元

固定 $j\ge1$，以 $+,-$ 表 $j,j-1$。令
$$
            b_j(x)=1-x^2/j^2,\qquad
            D_\pm=M\sqrt{b_j(S)}\big|_{H_\pm}.
$$
则对任意 $h_+\in\mathcal A_j,\ h_-\in\mathcal A_{j-1}$，两份径向形状可不同，
$$
 \boxed{\quad
     \langle\Gamma_j h_+,b_j(S)\Gamma_{j-1}h_-\rangle
            =\langle h_+, W_j b_j(N_-) h_-\rangle .
       \quad}                                                       \tag{3}
$$
取两枚光滑窗，原函数分别为 $f,g$。在[两层匹配 (3)](match.md)中混合光滑窗时，需先处理可能的反对称项。直接按两枚导数窗支撑分离作证。若 $f$ 的导数支撑严格早于 $g$ 的导数支撑，则在
$$
    \langle D_+ f(R_+)z_+, D_- g(R_-)z_-\rangle
$$
中插入 $2 b_j(S)(1-\cos(tM))/t^2$ 的型逼近。它将首槽内窗送到低带，支在次槽原函数为常数处，且磁系数为零。反序时将逼近移向低带，结果在高带也支在所需位置。故两种次序都给零。相同实导数窗时用匹配稿 (4) 证明中的复配对，得 (3)。其余情形按 12 径向能量稿的区间分割证明。具体地先在共同半径内把两个实导数窗用同一分割作阶梯逼近。每个子区间的端点避开两端速度权的谱原子，故可以由内侧实光滑窗在两份二次范数中同时逼近。不同区间对角外项为零，同区间用同窗式。线性与连续延拓即得 (3)。

由 (1)、(3) 和 $W_j$ 的速度交织，得到
$$
 \boxed{\begin{aligned}
     &\|Z_j h_+ - Z_{j-1} h_-\|^2\\
   &\quad +\left\|\sqrt{b_j(S)} S^\dagger
                      (N_j h_+ - N_{j-1} h_-)\right\|^2\\
   &=\left\|\sqrt{b_j(N_j)}(h_+-W_j h_-)\right\|^2 .
 \end{aligned}}                                                     \tag{4}
$$
左侧的向量留在原物理静止自旋行，右侧在速度表示中匹配。特别对任意有限列 $h_l\in\mathcal A_l$，可在 (4) 取 $h_+=h_j,\ h_-=h_{j-1}$ 后逐层求和。对两份端点之差还可用任意正权 $a_j$，
$$
     \|Z_m h_m-Z_k h_k\|^2\le
       \left(\sum_{j=k+1}^m a_j^{-1}\right)
       \sum_{j=k+1}^m a_j
          \left\|\sqrt{b_j(N_j)}(h_j-W_j h_{j-1})\right\|^2 .
$$

## 同窗逐层恒等式

取同一 $\phi$ 定义所有 $h_j=h_j(\phi)$。记 $\mathcal U_j$ 为[一阶式](transport.md)中的等距，$\mathcal G_j$ 为其定义域，则
$$
 \boxed{\begin{aligned}
      g_j&=\sqrt{b_j(N_j)}(h_j-W_jh_{j-1})\in\mathcal G_j ,\\
      Z_m h_m&=Z_0 h_0+\sum_{j=1}^m \Pi_0\mathcal U_j g_j .
 \end{aligned}}                                                     \tag{5}
$$
确实 $g_j=\phi(R_j) C_j z_{R,j}$，在低带小于 $R$ 的部分，$I_j^* z_{R,j}$ 可换为 $z_{R,j-1}$。由[一阶式 (a)](transport.md)得
$\mathcal U_j g_j=\sqrt{b_j(S)}(\Gamma_j h_j-\Gamma_{j-1}h_{j-1})$，投零行再求和即得。任意 $l$ 的径向形状同时乘 $e^{-i\lambda r}$ 时，$g_j$ 也只需乘 $e^{-i\lambda R_j}$。用 (2) 及[一阶稿 (1)](transport.md)可对 (5) 取两端高相位，右侧各项除去共同符号 $-i\operatorname{sgn}\lambda$，给
$$
      W_{m0}^* h_m
             =h_0+\sum_{j=1}^m W_{j0}^*g_j .
$$
这里 $W_{j0}^*\sqrt{b_j(N_j)}=W_{j0}^*$，因为只读速度零行。

**边界。** (4) 是每一有限角层的精确平方差，(5) 的求和项不必正交。本页没有从输入 $h_j$ 的逐层收缩式推出跨无穷多层的总费用有限，也没有假设 $\mathcal A_j$ 在整数速度的各层下不变。

[resistance]: ../../20261212-ising-12-scale-flow/resistance.md
