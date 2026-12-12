# 高纵频的对数相位将全部局域纵动量带走

ising-max-03，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限自由态的实际磁切线列 $X_i\to X$。采用 t16w [慢纵窗 (1)–(4)][slow]、[两端 (1)–(3)][ends]、[局域纵荷 (1)–(5)][local]、[真空重数识别][vacuum]和本端 [半侧提升 (1)–(3)](side.md)及所引候选前提。$2ab=k^2+M^2$，$E=(a+b)/\sqrt2$，物理纵平移相位 $e^{itb}$。本页中「高」说的是 $\log b$ 的振荡频率，$b$ 本身可固定在正紧带。

## 慢纵坐标的换元

在能量紧 Hilbert 超积 $\mathcal L$ 中，取任意 $N_i\to_\omega\infty$，$\xi=v_{\rm lab}/N_i$。令 $\rho$ 为这份尺度上同时读取 $(\xi,y)$ 的动量测度，用于有限位置的窗，**未除以** $b$。它与 $b$ 强对易。设 $f_i$ 为实函数，趋于 $f$，在 $b>0$ 每个紧段上按 $C^\infty$ 收敛。记
$$
                    U=[\exp(i N_i f_i(b_i))].
$$
这是 $\mathcal L$ 上酉算子，零点可给任意相位。则在 $b>0$ 部分
$$
     \boxed{\qquad
         U^*\rho(F)U=\rho\big(F(\xi+f'(b),y)\big),
                           \qquad F\in C_c^\infty(\mathbb R^2).
       \qquad}                                                      \tag{1}
$$
右式使用联合演算，即先在正紧 $b$ 带内以 $b$ 的函数乘两变量测试作一致逼近。该式是对**随列变化的高频相位**的结论。$\rho$ 与固定 $b$ 演算对易不能直接给 (1)。

取投影 $P=P_{A,B}$ 再限 $b\ge b_0>0$，在该压缩上写 $R=P R_N(F)P$，用慢纵窗稿的符号，略去 $i$。因 $P$ 与 $b$ 对易，
$$
   i[b,R]=-N^{-1}P R_N(\partial_\xi F)P,\qquad
                         \|[b,[b,R]]\|=O(N^{-2}) .
$$
在该 $b$ 带附近将 $f_i$ 乘固定紧窗。用 Fourier 演算及一次 Duhamel 展开，
$$
     i N [f_i(b),R]
            =- f_i'(b)P R_N(\partial_\xi F)P+O(N^{-1}).
$$
余项以 $\int|t|^2|\widehat f_i(t)|dt$ 和第二交换子控制，截断后统一。适用于紧支有界光滑族。令 $U_r=[e^{ir N_i f_i(b_i)}]$，$0\le r\le1$。取固定测试 $F$，$U_r^*P\rho(F)P U_r$ 的矩阵元关于 $r$ 在极限可求导，导数为
$$
                U_r^* f'(b) P\rho(\partial_\xi F)P U_r .
$$
确实两次 $r$ 导数在原列一致有界，由两次纵交换及 Fourier 演算得到，或对上式主项再用一次纵交换，余项按一致小量处理。这里 $P$ 只用原列带投影的超积，压缩等式按带内代表读。对乘固定 $b$ 函数的测试亦然。将 $F$ 换成 $F(\xi+(1-r)f'(b),y)$ 时导数相消。可先把 $b$ 分成固定小片，由 $\rho$ 的正型上盖，函数和导数误差都随片宽一致趋零。积分并穷尽所取能带就得 (1)。

## 局域荷

设 $v\in\mathcal L$，$b>0$ 于 $v$，且本尺度的测量中纵坐标仅见零点，总动量为 $b$。若 $f'(b)\ne0$ 于 $v$ 的 $b$ 谱几乎处处，则
$$
  \boxed{\qquad
                b^0 Uv=0,\qquad
       \langle Uv,\pi(A)Uv\rangle
                    =\|v\|^2\langle\Omega_X,A\Omega_X\rangle
                        \quad(A\in\mathfrak A_X).
       \qquad}                                                      \tag{2}
$$
第一式按零空间读。确实 (1) 和联合正性给 $Uv$ 的有限站只在 $\xi=f'(b)$，故零点质量为零。对 $0\le g\le1$ 光滑紧支横窗，局域纵荷 $H^0_g$ 满足
$$
              0\le H^0_g\le\rho(\gamma(\xi/\epsilon)g(y))
                             \qquad(\epsilon>0).
                                                                    \tag{3}
$$
这里 $\gamma$ 为偶、非负、径向非增的标准平顶紧窗。为核对，限原列固定能带，先取任意固定二幂 $l$。从 $\gamma(v_{\rm lab}/l)$ 增到 $\gamma(v_{\rm lab}/(\epsilon N_i))$，按二幂相邻窗差和末段倍率 $[1,2]$ 求和。每项下盖用慢纵窗稿 (1)，总误差不超过 $C_{A,B,g}l^{-2/7}$。先取超滤极限，再送 $l\to\infty$ 即得 (3)，最后按 $b$ 有界带稠密性延拓。令 $\epsilon\downarrow0$，再令 $g\uparrow1$，得 $b^0Uv=0$，真空式见 t16w 真空重数稿。可先限 $b$ 的正紧段，再在零空间取闭包。只用局域纵荷的**零空间**，没有要求 $Uv$ 的真实二次矩等于可见二次矩。

## 两楔中的波

若 $v\in P\mathcal T_n$，$b>0$，则满足 (2) 的纵坐标前提。确实 $v$ 的真实二次荷谱紧保证总量为 $b$，两个整楔的有界制备各自消去一侧离零的纵动量，见[整带稿 (4) 后](band.md)。特别地，
$$
   \boxed{\qquad
      v\in P\mathcal T_n,\quad b>0,\quad |t_i|\to_\omega\infty
              \ \Longrightarrow\ 
                         [b_i^{it_i}]v\in\ker b^0 .
          \qquad}                                                  \tag{4}
$$
取 $N_i=|t_i|$ 并在超滤上固定符号，$f_i=\pm\log b$ 即可。(4) 对一切变化率成立。它允许原向量在目标真空表示之外。

[slow]: ../../20261211-conformal-locality/horizon/slow.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[local]: ../../20261211-conformal-locality/midpoint/local.md
[vacuum]: ../../20261211-conformal-locality/midpoint/boost.md
