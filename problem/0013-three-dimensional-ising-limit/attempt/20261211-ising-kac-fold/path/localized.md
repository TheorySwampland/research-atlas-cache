# 紧片上物理梯度的条件加权

使用[小时条件矩 (1)–(6)](clock.md)和本端[空孔梯度 (3)][hole]的候选前提。固定一条实际磁切线，$\pi$ 为真面律，$P_s=e^{-sA}$，$D^*D=A$。在固定参考下 $\mathscr H=L^2(\pi M)$。对有界紧片 $E$，写
$$
                 \Gamma_E(u)=\int_E|D_y u|^2 M(dy).
$$
位置紧片固定，不要求 $u$ 局部。下文的各项均可用复数向量。

## 加权估计

$0<s\le1$，任意 $v\in L^2(\pi)$，$W\ge0$ 为**任意**可测的真面函数，$m\ge1$ 为任意固定实数。则
$$
 \boxed{\quad
   E_\pi[W\,\Gamma_E(P_s v)]
        \le C_{E,m}\,s^{-1-2/m}
                 \|P_s W^{2m}\|_\infty^{1/(2m)}\|v\|_2^2 .
 \quad}                                                            \tag{1}
$$
特别 $W$ 不需可微。若 $\|P_s W^q\|_\infty^{1/q}\le C_q s^{-\lambda}$ 对任意固定 $q\ge1$ 成立，则对 $u=\mathbf1_{[0,N]}(A)u$，$N\ge1$，有
$$
              E_\pi W\,\Gamma_E(u)
                       \le C_{E,\delta} N^{1+\lambda+\delta}\|u\|_2^2
                           \qquad (\delta>0).                     \tag{2}
$$
只须取 $s=1/N$，$v=e^{s A}u$。若 $W$ 为实有号，均改用绝对值。

## 证明

取边长 $c s$ 的网格片 $B$，片心 $o$，$c$ 固定充分小。令 $H_B=A_{c' s}^o$ 为高度、宽度与片边长同阶的标准正磁窗，已按该尺度的磁单位归一。记 $h_B=D u_{H_B}$，$M^B= h_B^2 M$。由[空孔梯度][hole]在同片改用该参考，有
$$
            |D_y P_s v|\le C\, h_B(y)P_s |v|
                                     \quad (y\in B,\ \pi M\text{ 几乎处处}).
                                                                    \tag{3}
$$
确切地，将短窗 $A_l^y$ 投到半宽 $c_1s$ 的侧顶壁。$v$ 在高度 $s$，变化可用投壁振幅乘 $P_s|v|$ 上盖。该振幅与 $\Gamma_\xi(A_l^y,H_B)$ 的比有确定上盖，由两段乘法和固定倍 Harnack。先对紧支有界磁柱取格极限、再取短窗极限即得 (3)。一般 $v$ 在二次空间逼近，$D P_s$ 有二次算子界，$P_s|v|$ 在二次空间连续，取几乎处处子列即可。

于是
$$
       \Gamma_E(P_s v)\le C (P_s |v|^2) Z_s,\qquad
          Z_s=\sum_{B\cap E\ne\varnothing} M^B(B),\qquad
         \|P_s Z_s^q\|_\infty^{1/q}\le C_{E,q}s^{-3}.               \tag{4}
$$
最后一式用[小时条件矩 (1)](clock.md)。换到片单位后 $s M^B(B)$ 至常数为固定参考的片质量，时间也与一同阶。片数至多 $C_E s^{-2}$，用条件 Minkowski 即得。这里未将所有片的参考改成同一固定窗。

写 $u=P_s v$。对测度 $\Gamma_E(u)\pi$ 用 Hölder，得
$$
 E_\pi[W\Gamma_E(u)]
       \le (E_\pi \Gamma_E(u))^{1-1/m}
                         (E_\pi[W^m\Gamma_E(u)])^{1/m}.
$$
第一因子内的量至多 $C s^{-1}\|v\|_2^2$，直接由 $D^*D=A$。第二因子内由 (4) 及 $P_s$ 的自伴性至多
$$
  C E_\pi\{|v|^2 P_s(W^m Z_s)\}
              \le C_E s^{-3}\|v\|_2^2\|P_s W^{2m}\|_\infty^{1/2}.
$$
可先把非负变量截断，再单调取限。合并即得 (1)。额外小幂的来源是只在高阶矩中付紧片的覆盖数。

[hole]: ../generator/drift.md
